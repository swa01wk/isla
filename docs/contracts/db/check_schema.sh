#!/usr/bin/env bash
# Loads schema.sql into an empty database first, then runs privacy and separation checks (ADR-003, ADR-010, ADR-017;
# checks 26-61 added 2026-12-02 for CR-01 chat and memory, ADR-036, ADR-037).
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

# ---- CR-01 (2026-12-02): conversations (ADR-036) and memory (ADR-037) ----
O=00000000-0000-0000-0000-000000000004; GRP=40000000-0000-0000-0000-000000000001; GC=50000000-0000-0000-0000-000000000001
MG=20000000-0000-0000-0000-000000000002; MO=20000000-0000-0000-0000-000000000001
$P -q <<SQL
create role t_worker login in role isla_worker; create role t_consent login in role isla_consent;
insert into core.app_user(id,kind,display_name) values ('$O','account','Operator');
insert into core.staff_role(user_id,role,granted_by) values ('$O','operator','$ORG');
insert into core.planning_group(id,owner_id) values ('$GRP','$ORG');
update core.workspace set planning_group_id='$GRP' where id='$W';
insert into core.planning_group_member(group_id,user_id) values ('$GRP','$ORG'),('$GRP','$G'),('$GRP','$K');
insert into core.conversation(id,workspace_id,kind) values ('$GC','$W','group');
insert into core.message(id,conversation_id,workspace_id,seq,author_kind,author_member_id,kind,body,mentions_companion)
  select gen_random_uuid(),'$GC','$W',s,'member','$MO','text','message '||s, s=35 from generate_series(1,35) s;
update core.conversation set last_seq=35, companion_last_seq=2 where id='$GC';
SQL
echo "26 api reads private chat table directly (deny): $(q "set role t_api; select * from private.companion_message")"
echo "27 guest posts in own private chat (seq 1): $(q "set role t_api; select seq from private.post_own_companion_message('$G','$W','under 400 for coffee','c1')")"
echo "28 same post retried (seq 1): $(q "set role t_api; select seq from private.post_own_companion_message('$G','$W','under 400 for coffee','c1')")"
echo "29 another member lists it (0): $(q "set role t_api; select count(*) from private.my_companion_messages('$K','$W',null,50) where body like '%400%'")"
echo "30 agent reads the private chat for the member who asked (1): $(q "set role t_agent; select count(*) from private.read_own_private_chat('$G','$W')")"
echo "31 agent reads it on another member's behalf (0): $(q "set role t_agent; select count(*) from private.read_own_private_chat('$K','$W')")"
echo "32 agent reads group messages directly (deny): $(q "set role t_agent; select * from core.message")"
echo "33 agent reads group messages for a mention (30): $(q "set role t_agent; select count(*) from core.read_group_messages_for_reply('$GC',35)")"
echo "34 oldest message in that read (6): $(q "set role t_agent; select min(seq) from core.read_group_messages_for_reply('$GC',35)")"
echo "35 agent read without a mention (0): $(q "set role t_agent; select count(*) from core.read_group_messages_for_reply('$GC',34)")"
echo "36 member reads the group chat (35): $(q "begin; set role t_api; set local app.actor_id='$K'; select count(*) from core.message; rollback")"
echo "37 operator, not a member, reads the group chat (0): $(q "begin; set role t_api; set local app.actor_id='$O'; select count(*) from core.message; rollback")"
echo "38 research agent reads group chat (deny): $(q "set role t_ra; select * from core.message")"
echo "39 consent filter reads group chat (deny): $(q "set role t_consent; select * from core.message")"
echo "40 member posts as someone else (RLS deny): $(q "begin; set role t_api; set local app.actor_id='$K'; insert into core.message(id,conversation_id,workspace_id,seq,author_kind,author_member_id,kind,body) values (gen_random_uuid(),'$GC','$W',36,'member','$MG','text','x'); rollback")"
echo "41 member edits someone else's message (UPDATE 0): $(q "begin; set role t_api; set local app.actor_id='$K'; update core.message set body='y' where seq=1; rollback")"
echo "42 save memory without consent (deny): $(q "set role t_api; select private.save_memory_entry('$G','preference','Prefers quiet cafés',null,null,'chat','$W')")"
$P -q -c "insert into core.consent_event(id,user_id,consent_kind,status,notice_version) values (gen_random_uuid(),'$G','memory','given','n1'),(gen_random_uuid(),'$K','memory','given','n1')"
echo "43 save a health fact after consent (refused): $(q "set role t_api; select private.save_memory_entry('$G','note','I''m fasting this week',null,null,'chat','$W')")"
echo "44 save an allowed entry (t): $(q "set role t_api; select private.save_memory_entry('$G','preference','Prefers quiet cafés',null,null,'chat','$W') is not null")"
echo "45 another person reads it (0): $(q "set role t_api; select count(*) from private.my_memory('$K')")"
echo "46 context for the member who owns it (1): $(q "set role t_agent; select count(*) from private.memory_for_context('$G','$W')")"
$P -q -c "insert into core.memory_setting(user_id,paused_at) values ('$G',now())"
echo "47 context while paused (0): $(q "set role t_agent; select count(*) from private.memory_for_context('$G','$W')")"
$P -q -c "delete from core.memory_setting where user_id='$G'"
echo "48 group entry with a money amount (deny): $(q "begin; set role t_api; set local app.actor_id='$G'; insert into core.group_memory_entry(id,group_id,author_id,kind,body,source,consent_event_id) select gen_random_uuid(),'$GRP','$G','note','Meera can spend ₹400','typed',id from core.consent_event where user_id='$G' and consent_kind='memory'; rollback")"
echo "49 group entry with a sensitive term (deny): $(q "begin; set role t_api; set local app.actor_id='$G'; insert into core.group_memory_entry(id,group_id,author_id,kind,body,source,consent_event_id) select gen_random_uuid(),'$GRP','$G','note','Kabir is religious about Sundays','typed',id from core.consent_event where user_id='$G' and consent_kind='memory'; rollback")"
$P -q -c "insert into core.group_memory_entry(id,group_id,author_id,kind,body,source,consent_event_id) select '60000000-0000-0000-0000-000000000001','$GRP','$G','habit','Usually Sunday afternoons','chat',id from core.consent_event where user_id='$G' and consent_kind='memory'"
echo "50 group member reads group memory (1): $(q "begin; set role t_api; set local app.actor_id='$K'; select count(*) from core.group_memory_entry; rollback")"
echo "51 non-member reads group memory (0): $(q "begin; set role t_api; set local app.actor_id='$O'; select count(*) from core.group_memory_entry; rollback")"
echo "52 agent reads group memory for the plan (1): $(q "set role t_agent; select count(*) from core.group_memory_for_workspace('$W')")"
echo "53 agent reads group memory for another plan (0): $(q "set role t_agent; select count(*) from core.group_memory_for_workspace('$W2')")"
echo "54 agent writes memory (deny): $(q "set role t_agent; insert into core.group_memory_entry(id,group_id,author_id,kind,body,source,consent_event_id) values (gen_random_uuid(),'$GRP','$G','note','x','chat',gen_random_uuid())")"
echo "55 another member deletes the entry (DELETE 0): $(q "begin; set role t_api; set local app.actor_id='$K'; delete from core.group_memory_entry; rollback")"
echo "56 group owner deletes it (DELETE 1): $(q "begin; set role t_api; set local app.actor_id='$ORG'; delete from core.group_memory_entry; rollback")"
$P -q -c "insert into core.moderation_case(id,target_type,target_id,reason,exposes_personal,reported_by) select 'MC-2026-0001','message',id,'abusive',false,'$K' from core.message where seq=5"
echo "57 member reports a message with a snapshot (INSERT 0 1): $(q "begin; set role t_api; set local app.actor_id='$K'; insert into core.message_report(id,case_id,message_id,reported_by,snapshot_text,snapshot_author_name,snapshot_posted_at) select gen_random_uuid(),'MC-2026-0001',id,'$K',body,'Aarav',created_at from core.message where seq=5; commit")"
echo "58 operator reads the report snapshot (1): $(q "begin; set role t_api; set local app.actor_id='$O'; select count(*) from core.message_report; rollback")"
echo "59 a member who is not the reporter reads it (0): $(q "begin; set role t_api; set local app.actor_id='$G'; select count(*) from core.message_report; rollback")"
echo "60 worker posts an accepted Companion reply into the private chat (seq 2): $(q "set role t_worker; select private.post_companion_reply('$W','$MG','Got it. I can suggest a ₹400 limit on the café for you to confirm.',null,null,null)")"
echo "61 withdrawing memory deletes personal and authored group entries (2): $(q "set role t_api; select private.forget_memory('$G')")"
