#!/usr/bin/env bash
# Loads schema.sql into an empty database first, then runs privacy and separation checks (ADR-003, ADR-010, ADR-017).
# Usage: check_schema.sh <pg socket dir or host> <empty database name>. Each line prints the expected result in brackets.
D=$1; DB=$2; P="psql -h $D -U postgres -d $DB -tA"
$P -q <<'SQL'
create role t_api login in role isla_api; create role t_ra login in role isla_research_agent; create role t_agent login in role isla_agent;
insert into core.app_user(id,kind,display_name) values ('00000000-0000-0000-0000-000000000001','account','Aarav'),('00000000-0000-0000-0000-000000000002','guest','Meera'),('00000000-0000-0000-0000-000000000003','guest','Kabir');
insert into core.workspace(id,owner_id,kind,initiation_label) values ('10000000-0000-0000-0000-000000000001','00000000-0000-0000-0000-000000000001','plan_next','unknown');
insert into core.membership values ('20000000-0000-0000-0000-000000000001','10000000-0000-0000-0000-000000000001','00000000-0000-0000-0000-000000000001','owner',null,now(),null,null),('20000000-0000-0000-0000-000000000002','10000000-0000-0000-0000-000000000001','00000000-0000-0000-0000-000000000002','member',null,now(),null,null),('20000000-0000-0000-0000-000000000003','10000000-0000-0000-0000-000000000001','00000000-0000-0000-0000-000000000003','member',null,now(),null,null);
insert into private.member_condition(id,workspace_id,member_id,item_id,target_kind,revision_no,condition_kind,hard,spend_ceiling) values ('30000000-0000-0000-0000-000000000001','10000000-0000-0000-0000-000000000001','20000000-0000-0000-0000-000000000002','itm_cafe0001','stop',3,'spend_ceiling',true,620);
SQL
W=10000000-0000-0000-0000-000000000001; ORG=00000000-0000-0000-0000-000000000001; G=00000000-0000-0000-0000-000000000002; K=00000000-0000-0000-0000-000000000003
q(){ $P -c "$1" 2>&1 | grep -v -E "^(SET|BEGIN|ROLLBACK)$" | grep -E -v "^\s*\^?$" | grep -v "^LINE" | head -1; }
echo "1 api reads private table directly (deny): $(q "set role t_api; select * from private.member_condition")"
echo "2 guest's own ceiling: $(q "set role t_api; select spend_ceiling from private.my_conditions('$G','$W')")"
echo "3 other member's 'own' count (0): $(q "set role t_api; select count(*) from private.my_conditions('$K','$W')")"
echo "4 group counts (item|1): $(q "set role t_api; select * from private.condition_counts('$K','$W')")"
for r in "520,600" "580,660" "700,800"; do echo "5 fit counts fits|uncertain|exceeds for $r: $(q "set role t_agent; select fits,uncertain,exceeds from private.spend_fit('$ORG','$W','itm_cafe0001',$r,false)")"; done
echo "6 guest's own label 580-660: $(q "set role t_api; select my_label from private.spend_fit('$G','$W','itm_cafe0001',580,660,true)")"
echo "7 organizer's own label (no_condition): $(q "set role t_api; select my_label from private.spend_fit('$ORG','$W','itm_cafe0001',580,660,true)")"
echo "8 non-member (0 rows): $(q "set role t_api; select count(*) from private.spend_fit('00000000-0000-0000-0000-00000000dead','$W','itm_cafe0001',580,660,false)")"
echo "9 research agent reads core (deny): $(q "set role t_ra; select * from core.workspace")"
echo "10 research agent reads identity map (deny): $(q "set role t_ra; select * from research_identity.pseudonym_map")"
echo "11 research agent reads private fn (deny): $(q "set role t_ra; select * from private.condition_counts('$K','$W')")"
echo "12 agent writes a revision (deny): $(q "set role t_agent; insert into core.revision(workspace_id,revision_no,origin,material,agreement_status,budget,content_hash,committed_by,request_id,validator_version) values ('$W',1,'owner_edit',true,'agreed','{}','x','$ORG','r','v')")"
echo "13 response for someone else (RLS deny): $(q "begin; set role t_api; set local app.actor_id='$K'; insert into core.response(id,workspace_id,member_id,actor_user_id,response_type,target_revision_no,request_id) values (gen_random_uuid(),'$W','20000000-0000-0000-0000-000000000002','$K','accept',3,'k'); rollback")"
echo "14 own response (allowed): $(q "begin; set role t_api; set local app.actor_id='$K'; insert into core.response(id,workspace_id,member_id,actor_user_id,response_type,target_revision_no,request_id) values (gen_random_uuid(),'$W','20000000-0000-0000-0000-000000000003','$K','accept',3,'k2'); rollback")"
echo "15 api updates audit log (deny): $(q "set role t_api; update ops.audit_event set reason='x'")"
W2=10000000-0000-0000-0000-000000000002
$P -q -c "insert into core.workspace(id,owner_id,kind,initiation_label) values ('$W2','$K','plan_next','unknown'); insert into core.membership values ('20000000-0000-0000-0000-000000000009','$W2','$K','owner',null,now(),null,null); insert into core.revision(workspace_id,revision_no,origin,material,agreement_status,budget,content_hash,committed_by,request_id,validator_version) values ('$W2',1,'owner_edit',true,'unconfirmed','{}','h','$K','r','v'),('$W',1,'owner_edit',true,'unconfirmed','{}','h','$ORG','r','v')"
echo "16 guest sets a condition via function (uuid): $(q "set role t_api; select private.set_condition('$G','$W','{\"target\":{\"kind\":\"stop\",\"item_id\":\"itm_walk0001\"},\"revision_no\":3,\"condition_kind\":\"time\",\"hard\":true,\"time\":{\"not_after\":\"17:00\"},\"note\":\"need to leave by five\"}'::jsonb) is not null")"
CID=$($P -c "select id from private.member_condition where item_id='itm_walk0001'" | head -1)
echo "17 another member updates it (deny): $(q "set role t_api; select private.update_condition('$K','$CID','{\"hard\":false}'::jsonb,false)")"
echo "18 non-member sets a condition (deny): $(q "set role t_api; select private.set_condition('$ORG','$W2','{\"target\":{\"kind\":\"stop\",\"item_id\":\"itm_walk0001\"},\"revision_no\":1}'::jsonb)")"
echo "19 agent reads the note for the member who asked: $(q "set role t_agent; select private.read_own_note('$G','$CID')")"
echo "20 agent reads the note on another member's behalf (empty): [$(q "set role t_agent; select coalesce(private.read_own_note('$K','$CID'),'')")]"
echo "21 member of W reads W2 revisions (0): $(q "begin; set role t_api; set local app.actor_id='$ORG'; select count(*) from core.revision where workspace_id='$W2'; rollback")"
echo "22 member of W reads own revisions (1): $(q "begin; set role t_api; set local app.actor_id='$ORG'; select count(*) from core.revision where workspace_id='$W'; rollback")"
echo "23 no actor set reads workspaces (0): $(q "set role t_api; select count(*) from core.workspace")"
echo "24 member leaves → conditions retired (2): $(q "set role t_api; select private.retire_member_conditions('$W','20000000-0000-0000-0000-000000000002')")"
echo "25 counts after leaving (0 rows): $(q "set role t_api; select count(*) from private.condition_counts('$ORG','$W')")"
