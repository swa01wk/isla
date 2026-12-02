"""Staff consoles S-34–S-47 (J-09, J-10, J-08). Wireframe fidelity, desktop, fluid pages."""
from data import *

S = {}
G = dict(ink="#17211E", mid="#5C6964", line="#C9D0CD", fill="#F3F5F4", bg="#FFFFFF")


def reg(key, title, h):
    def d(fn):
        S[key] = (title, fn, h)
        return fn
    return d


OPS_NAV = [("Moderation", "S-34"), ("Controls", "S-35"), ("Venues", "S-36"), ("Guide supply", "S-37")]
RES_NAV = [("Study setup", "S-38"), ("Study overview", "S-39"), ("Operations", "S-40"), ("Intake", "S-41"), ("Cases", "S-42"),
           ("Metrics", "S-44"), ("Briefs", "S-45"), ("Decisions", "S-46"), ("Withdrawals", "S-47")]


def nav(items, active, label):
    lis = "".join(
        f'<li style="list-style:none"><a href="{F(s)}"{" aria-current=\"page\"" if s == active else ""} style="display:block;padding:8px 12px;border-radius:6px;'
        f'font-size:14px;line-height:20px;text-decoration:none;color:{G["ink"]};font-weight:{700 if s == active else 400};'
        f'background:{G["fill"] if s == active else "transparent"};border:1px solid {G["line"] if s == active else "transparent"}">{n}</a></li>' for n, s in items)
    return (f'<nav aria-label="{label}" style="flex:1 1 200px;max-width:240px;min-width:180px;border-right:1px solid {G["line"]};padding:16px 12px">'
            f'<p style="margin:0 0 8px;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:{G["mid"]}">{label}</p>'
            f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:2px">{lis}</ul></nav>')


def console(sid, area, title, sub, content, actions=""):
    items = OPS_NAV if area == "ops" else RES_NAV
    label = "Ops console" if area == "ops" else "Research console"
    head = (f'<header style="display:flex;justify-content:space-between;gap:16px;align-items:flex-start;flex-wrap:wrap">'
            f'<div><p style="margin:0;font-size:12px;color:{G["mid"]};font-family:{MONO_FONT}">{sid} · wireframe</p>'
            f'<h1 style="margin:4px 0 0;font-size:24px;line-height:32px;font-family:{HEAD_FONT}">{title}</h1>'
            f'<p style="margin:4px 0 0;font-size:14px;line-height:20px;color:{G["mid"]}">{sub}</p></div>'
            f'<div style="display:flex;gap:8px;flex-wrap:wrap">{actions}</div></header>')
    top = (f'<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 24px;border-bottom:1px solid {G["line"]};background:{G["bg"]}">'
           f'<strong style="font-family:{HEAD_FONT}">Isla · {label}</strong><span style="font-size:13px;color:{G["mid"]}">Signed in: Priya (operator) · TOTP verified</span></div>')
    return (f'<div style="min-height:100vh;background:{G["bg"]};font-family:{BODY_FONT};color:{G["ink"]};font-size:14px;line-height:20px">{top}'
            f'<div style="display:flex;flex-wrap:wrap">{nav(items, sid, label)}'
            f'<main style="flex:999 1 560px;min-width:0;padding:24px;display:flex;flex-direction:column;gap:20px;max-width:1100px">{head}{content}</main></div></div>')


def wb(label, inner="", h=None):
    hh = f"min-height:{h}px;" if h else ""
    return (f'<section style="border:1px solid {G["line"]};border-radius:8px;padding:16px;display:flex;flex-direction:column;gap:10px;{hh}">'
            f'<h2 style="margin:0;font-size:15px;line-height:20px;font-family:{HEAD_FONT}">{label}</h2>{inner}</section>')


def wbtn(label, href=None, strong=False):
    st = (f'display:inline-flex;align-items:center;min-height:36px;padding:0 14px;border-radius:6px;border:1px solid {G["ink"] if strong else G["line"]};'
          f'background:{G["ink"] if strong else G["bg"]};color:{"#FFFFFF" if strong else G["ink"]};font-size:14px;font-weight:600;text-decoration:none;font-family:{BODY_FONT}')
    return f'<a href="{href}" style="{st}">{label}</a>' if href else f'<button type="button" style="{st}">{label}</button>'


def tag(t):
    return f'<span style="display:inline-block;padding:1px 8px;border:1px solid {G["line"]};border-radius:999px;font-size:12px;font-weight:600;background:{G["fill"]}">{t}</span>'


def table(head, rows, caption=""):
    th = "".join(f'<th scope="col" style="text-align:left;padding:8px 10px;border-bottom:2px solid {G["ink"]};font-size:12px;text-transform:uppercase;letter-spacing:.04em;white-space:nowrap">'
                 f'<button type="button" style="all:unset;cursor:pointer">{x} ↕</button></th>' for x in head)
    tr = "".join("<tr>" + "".join(f'<td style="padding:8px 10px;border-bottom:1px solid {G["line"]};vertical-align:top;overflow-wrap:anywhere">{c}</td>' for c in r) + "</tr>" for r in rows)
    cap_ = f'<caption style="text-align:left;padding:0 0 8px;color:{G["mid"]}">{caption}</caption>' if caption else ""
    return f'<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%">{cap_}<thead><tr>{th}</tr></thead><tbody class="tn">{tr}</tbody></table></div>'


def filters(*labels):
    return ('<form style="display:flex;gap:8px;flex-wrap:wrap;align-items:flex-end">' + "".join(
        f'<label style="display:flex;flex-direction:column;gap:4px;font-size:12px;font-weight:600">{l}<select style="min-height:36px;min-width:140px;border:1px solid {G["mid"]};border-radius:6px;padding:0 8px;font-family:{BODY_FONT}"><option>All</option></select></label>'
        for l in labels) + "</form>")


def kv(pairs):
    return (f'<dl style="margin:0;display:grid;grid-template-columns:200px 1fr;gap:6px 16px">' + "".join(
        f'<dt style="color:{G["mid"]}">{k}</dt><dd style="margin:0">{v}</dd>' for k, v in pairs) + "</dl>")


def runbox(title, lines):
    return (f'<section aria-label="Agent run" style="border:1px dashed {G["ink"]};border-radius:8px;padding:12px 16px;background:{G["fill"]}">'
            f'<p style="margin:0 0 6px;font-weight:700">{title} {tag("run panel")}</p><ol style="margin:0;padding-left:18px">' + "".join(f"<li>{l}</li>" for l in lines)
            + "</ol></section>")


def wfield(label, value=""):
    return (f'<label style="display:flex;flex-direction:column;gap:4px;font-size:13px;font-weight:600">{label}'
            f'<input type="text" value="{esc(value)}" style="min-height:36px;border:1px solid {G["mid"]};border-radius:6px;padding:0 10px;font-family:{BODY_FONT};font-size:14px"></label>')


def grid2(*items):
    return '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:16px">' + "".join(items) + "</div>"


@reg("S-34", "Moderation", 1000)
def s34():
    q = table(["Case", "Type", "Reason", "Content", "Age", "State"], [
        ["M-3107", tag("Message"), "Personal details", "Chat message, 10:20 am", "4 min", tag("Hidden pending")],
        ["R-2041", tag("Guide"), "Personal details", f'<a href="{F("S-34")}">Guide: {GUIDE_TITLE}</a>', "12 min", tag("Hidden pending")],
        ["R-2038", tag("Correction"), "Inaccurate", "Correction to Ulsoor Lake morning", "3 h", tag("Open")],
        ["R-2030", tag("Guide"), "Abusive", "Guide: CMH Road bookshops", "1 d", tag("Open")]], "4 open cases, newest first")
    msgcase = wb("Case M-3107 · reported message", kv([("Reported", "Today 10:24 am · reason: exposes someone's personal details"),
                                                       ("Message", "“Divya's flat is the one above the bakery on 12th Main, we could all meet there after”"),
                                                       ("Author and time", "Member #212 · today 10:20 am"),
                                                       ("Not shown", "The rest of the chat, the plan, other members")])
                 + '<div style="display:flex;gap:8px;flex-wrap:wrap">' + "".join(wbtn(x) for x in ["Keep hidden", "Restore", "Block user"]) + "</div>"
                 + wfield("Reason (required for every action)") + f'<p style="margin:0;color:{G["mid"]}">Only this message is visible to operators. Every action is audited.</p>')
    det = wb("Case R-2041", kv([("Reported", "Today 9:58 am · reason: shows my personal details"), ("Content snapshot", "Guide v2, hash 7f3a…c1 (frozen at report)"),
                                ("History", "Auto-hidden 9:58 am"), ("Private workspaces", "Not visible to operators")])
             + '<div style="display:flex;gap:8px;flex-wrap:wrap">' + "".join(wbtn(x) for x in ["Restore", "Edit", "Unpublish", "Revoke links", "Block user", "Remove media"]) + "</div>"
             + wfield("Reason (required for every action)") + f'<p style="margin:0;color:{G["mid"]}">Every action is audited.</p>')
    return console("S-34", "ops", "Moderation", "Reports of guides, corrections and chat messages", q + grid2(msgcase, det), wbtn("Controls", F("S-35")))


@reg("S-35", "Controls", 860)
def s35():
    t = table(["Switch", "Scope", "State", "Since", ""], [
        ["Public link", "isla.app/e/7KQ2", tag("Off"), "Today 10:01", wbtn("Release…")],
        ["Job kind", "outcome-email", tag("On"), "—", wbtn("Switch off")],
        ["Agent task", "propose_change", tag("On"), "—", wbtn("Switch off")],
        ["Tool", "venue_hours_lookup", tag("On"), "—", wbtn("Switch off")],
        ["Chat posting", "Plan w-8812 (reading continues)", tag("Off"), "Today 10:30", wbtn("Release…")],
        ["Chat posting", "Everywhere (reading continues)", tag("On"), "—", wbtn("Switch off")],
        ["Companion replies", "Group and private chats", tag("On"), "—", wbtn("Switch off")],
        ["Memory", "Saving and using entries", tag("On"), "—", wbtn("Switch off")]])
    rel = wb("Release isla.app/e/7KQ2", wfield("Remediation check", "Personal details removed in v3; checked by Priya") + wbtn("Release", None, True)
             + f'<p style="margin:0;color:{G["mid"]}">Blocked until a remediation check is recorded.</p>')
    em = wb("Emails with unknown outcome (never retried)", table(["Sent", "Kind", "To", ""], [["Today 8:00", "Outcome request", "member #41", wbtn("Mark reviewed")]]))
    return console("S-35", "ops", "Controls", "Kill switches and release", t + grid2(rel, em))


@reg("S-36", "Venue catalogue", 980)
def s36():
    t = table(["Venue", "Locality", "Price band", "Hours (valid until)", "Today", "Source", "Rights"], [
        ["Kaapi Katte", "Indiranagar 12th Main", "₹", "7–21 (15 Dec)", tag("Open"), "Venue page · 2 d", tag("Confirmed")],
        ["Roastery Lane", "Indiranagar", "₹₹₹", "8–20 (31 Dec)", tag("Open"), "Menu photo · 3 wk", tag("Confirmed")],
        ["Paper Kite Books", "CMH Road", "₹–₹₹", "Unknown Sundays", tag("Unknown"), "Owner call · 10 d", tag("Confirmed")],
        ["Lakeview Chaat", "Ulsoor", "₹", "—", tag("Unknown"), "Blog post", tag("Not used: no rights")]])
    ed = wb("Edit: Paper Kite Books", grid2(wfield("Category and character", "Bookshop · quiet"), wfield("Accessibility", "Step-free entrance: unknown"),
                                            wfield("Hours", "Mon–Sat 10–20; Sun unknown"), wfield("Google place (Phase G)", "")) + wbtn("Save", None, True))
    return console("S-36", "ops", "Venue catalogue", "Proposals use only venues with confirmed rights", filters("Locality", "Status", "Rights") + t + ed, wbtn("Import intake sheet"))


@reg("S-37", "Guide supply", 900)
def s37():
    t = table(["Guide", "Creator", "Seed permission", "Editorial check", "Label", ""], [
        [GUIDE_TITLE, CREATOR, tag("Recorded 20 Nov"), tag("Passed"), "Observed visit", wbtn("Unlist")],
        ["Ulsoor Lake morning and idli", "Farhan K.", tag("Recorded"), tag("Waiting"), "Observed visit", wbtn("Check")],
        ["CMH Road bookshops and chaat", "Isla team", tag("n/a"), tag("Passed"), "Demo", wbtn("Unlist")]])
    chk = wb("Editorial check: Ulsoor Lake morning", "".join(f'<label style="display:flex;gap:8px"><input type="checkbox"> {x}</label>' for x in
                                                            ["Sequence makes sense to a stranger", "Cost has a date", "Duration is plausible", "Tip is firsthand", "Uncertain details are marked unknown"])
             + wbtn("List in collection", None, True) + f'<p style="margin:0;color:{G["mid"]}">Blocked without a seed permission record.</p>')
    return console("S-37", "ops", "Guide supply", "Launch guides: permission, check, label", t + chk)


@reg("S-38", "Study setup", 1180)
def s38():
    card_ = wb("Experiment card · Indiranagar pilot r1", grid2(
        wfield("Question", "Does Isla help friend groups go out more than ordinary chat?"), wfield("Unit", "Friend group (8 enrolled)"),
        wfield("Eligibility", "Adults, Bengaluru, ≥3 members"), wfield("Assignment", "Crossover AB/BA, seed 41207"),
        wfield("Window", "6 weeks from first exposure"), wfield("Intervention", "Isla assisted vs ordinary chat"),
        wfield("Metric version", "metrics v1.2"), wfield("Cost ceiling", "₹2,000 model spend")) + wfield("Decision rules", "Decision rules §1–§3 (frozen text)")
        + '<div style="display:flex;gap:8px">' + wbtn("Freeze study", None, True) + "</div>" + f'<p style="margin:0;color:{G["mid"]}">After freeze, edits become amendments with author and rationale.</p>')
    groups = wb("Groups", table(["Group", "Recruitment", "Founder knows", "Meets", "Overlaps", "Order"], [
        ["G-01", "Referral", "No", "Fortnightly", "—", "AB"], ["G-02", "Community post", "Yes", "Monthly", "G-05 (1 person)", "BA"],
        ["G-03", "Referral", "No", "Weekly", "—", "AB"]]) + wbtn("Enrol a group"))
    am = wb("Amendments", f'<p style="margin:0;color:{G["mid"]}">None yet.</p>')
    return console("S-38", "research", "Study setup", "Fixed before the first exposure", card_ + groups + am, wbtn("Overview", F("S-39")))


@reg("S-39", "Study overview", 980)
def s39():
    tiles = grid2(*[wb(a, f'<p style="margin:0;font-size:28px;line-height:34px;font-weight:700" class="tn">{b}</p><p style="margin:0;color:{G["mid"]}">{c}</p>')
                    for a, b, c in [("Enrolled", "8 of 8", "groups"), ("Exposed", "5 of 8", "first offer sent"),
                                    ("Mature window", "Collection incomplete", "2 groups lack outcome forms"), ("Model spend", "₹146 of ₹2,000", "study cap")]])
    t = table(["Group", "Arm now", "Exposure", "Maturity", "Missing"], [
        ["G-01", "Isla", "Week 2", "Immature", "—"], ["G-02", "Chat", "Week 2", "Immature", "Outcome form"],
        ["G-06", "—", "Not yet", "No eligible observations yet", "—"]], "Breakdowns under 3 show “<3”")
    return console("S-39", "research", "Study overview", "Indiranagar pilot r1 · frozen 1 Dec", tiles + t,
                   wbtn("Operations", F("S-40")) + wbtn("Metrics", F("S-44")))


@reg("S-40", "Study operations", 900)
def s40():
    off = wb("Log an offer", grid2(wfield("Group", "G-02"), wfield("Arm", "Ordinary chat")) + wbtn("Issue outcome form link (S-24)", F("S-24"), True))
    inter = wb("Log an intervention", grid2(wfield("Group", "G-01"), wfield("What", "Reminder on WhatsApp by founder")) + wbtn("Log"))
    pr = wb("Prompt a next outing", wfield("Former guest", "member #17 (G-01)") + wbtn("Issue prompt link") + f'<p style="margin:0;color:{G["mid"]}">Plans started from it are labelled staff-prompted.</p>')
    log = table(["When", "Group", "Kind", "Arm", "By"], [["30 Nov", "G-01", "Offer", "Isla", "Priya"], ["30 Nov", "G-02", "Offer", "Chat", "Priya"],
                                                       ["1 Dec", "G-01", "Intervention", "—", "Founder"]])
    return console("S-40", "research", "Study operations", "Every offer and nudge is logged", grid2(off, inter, pr) + log)


@reg("S-41", "Evidence and case intake", 980)
def s41():
    up = wb("Import evidence", grid2(wfield("Kind", "Interview notes"), wfield("Group", "G-03")) + wbtn("Choose file") +
            kv([("Consent check", tag("Research permission: yes")), ("Raw file", "Extraction verified → 30-day deletion clock starts")]))
    q = wb("Quarantine", table(["File", "Reason"], [["g05-notes.docx", "No research permission for member #52"], ["g02-audio.m4a", "Corrupt"]]))
    case = wb("Case intake", grid2(wfield("Wanted outing", "Sunday breakfast walk"), wfield("What happened", "Did not go"),
                                   wfield("Obstacle stated", "Coffee stop too expensive for one person"), wfield("Source", "Interview 28 Nov")) + wbtn("Create case", F("S-42"), True))
    return console("S-41", "research", "Evidence and case intake", "Only with research permission", grid2(up, q) + case)


@reg("S-42", "Case inbox", 920)
def s42():
    t = table(["Case", "Group", "Question", "Evidence", "Review", "Agent"], [
        [f'<a href="{F("S-43")}">CASE-0142</a>', "G-03", "Q1 obstacle", "Interview + plan", tag("Needs review"), tag("candidate link")],
        ["CASE-0139", "G-01", "Q2 effort", "Outcome form", tag("Disputed"), "—"],
        ["CASE-0131", "G-05", "Q1 obstacle", "Interview", tag("Approved"), "—"]])
    run = runbox("Linking cases (AS-04)", ["Reading cases in G-03 — done", "Finding candidate duplicates — 2 found", "Waiting for review capacity (queue full)"])
    return console("S-42", "research", "Case inbox", "Agent suggestions are marked “candidate” until a reviewer accepts them",
                   filters("Group", "Question", "Evidence class", "Review status") + run + t, wbtn("Run linking"))


@reg("S-43", "Case detail and review", 1180)
def s43():
    tl = wb("Timeline", "<ol style='margin:0;padding-left:18px'><li>28 Nov · interview: “we stalled on the coffee place”</li><li>30 Nov · plan revision 2 agreed</li>"
                        "<li>7 Dec · attendance: 4 yes, 1 partly</li><li>8 Dec · organizer says all went · member says partly — <strong>disagreement</strong></li></ol>")
    ex = wb("Excerpts", table(["Offset", "Source", "Text"], [["412–488", "Interview", "“…the tasting was more than I could do this month…”"],
                                                             ["90–140", "Outcome form", "“Left before the bookshop.”"]]))
    run = runbox("Coding the case (AS-05)", ["Reading excerpts — done", "Proposing codes — done", "Finished: 2 candidate codes to review below"])
    codes = wb("Candidate codes", table(["Code", "Evidence span", "Competing explanation", "Unknowns", "Action"], [
        [tag("candidate") + " Cost ceiling at one stop", "412–488", "Time pressure", "Exact ceiling", '<div style="display:flex;gap:6px;flex-wrap:wrap">' + "".join(wbtn(x) for x in ["Accept", "Edit", "Reject"]) + "</div>"],
        [tag("candidate") + " Partial attendance", "90–140", "—", "Which stop", '<div style="display:flex;gap:6px;flex-wrap:wrap">' + "".join(wbtn(x) for x in ["Accept", "Split", "Merge"]) + "</div>"]])
        + wfield("Reason (required)") + f'<p style="margin:0;color:{G["mid"]}">Only a reviewer can approve; service identities cannot. Citations to withdrawn evidence block approval.</p>')
    return console("S-43", "research", "CASE-0142", "G-03 · Q1 obstacle · both accounts kept", tl + ex + run + codes, wbtn("Run coding") + wbtn("Request follow-up"))


@reg("S-44", "Snapshot and metrics", 1060)
def s44():
    t = table(["KPI", "Numerator", "Denominator", "Value", "Target", "Week"], [
        ["KPI-03 Activation", "5", "8", "5 of 8", "track", "1 Dec (provisional)"],
        ["KPI-04 Follow-through (Isla)", "3", "4", "3 of 4", "—", "provisional"],
        ["KPI-06 First corroborated outing", "3", "8", "3 of 8", "≥ 5 of 8", "provisional"],
        ["KPI-09 Correction spread", "<3", "—", "<3", "≥ 1 example", "suppressed"],
        ["KPI-10 Cost per corroborated outing", "₹146", "3", "₹48.67", "ceiling ₹2,000", "—"]], "Snapshot S-07 · Monday-start IST weeks")
    meta = wb("Versions", kv([("Query", "metrics v1.2"), ("Codebook", "v3"), ("Model", "gpt-6-luna (pinned)"), ("Exclusions", "G-06: not exposed")]))
    return console("S-44", "research", "Snapshot and metrics", "Counts reproduce from a frozen snapshot", t + meta, wbtn("Freeze snapshot", None, True) + wbtn("Brief", F("S-45")))


@reg("S-45", "Brief", 1100)
def s45():
    run = runbox("Drafting the brief (AS-06)", ["Reading snapshot S-07 — done", "Linking claims to evidence — 11 of 12", "Checking required contents — done"])
    chk = wb("Required contents", "".join(f'<label style="display:flex;gap:8px"><input type="checkbox" checked> {x}</label>' for x in
                                         ["Counts with denominators", "Strongest counterexample", "Evidence separated from interpretation", "Open questions"]))
    br = wb("Brief · week of 1 Dec", f'<p style="margin:0"><strong>Evidence.</strong> 5 of 8 groups reached a first agreed revision [S-07: KPI-03].</p>'
                                     f'<p style="margin:0"><strong>Interpretation.</strong> {tag("interpretation")} Private ceilings seem to unblock coffee stops.</p>'
                                     f'<p style="margin:0"><strong>Counterexample.</strong> G-02 agreed but did not go [CASE-0139].</p>'
                                     f'<p style="margin:0;color:{G["mid"]}">Flag: one source incomplete (outcome forms for G-04).</p>', 260)
    return console("S-45", "research", "Brief", "Opens snapshot S-07 exactly", run + grid2(br, chk), wbtn("Draft with agent") + wbtn("Approve brief", F("S-46"), True))


@reg("S-46", "Decision log", 1040)
def s46():
    form = wb("Record a decision", grid2(*[wfield(x, v) for x, v in [("Date", "8 Dec 2026"), ("Reviewer", "Product lead"), ("Question", "Q1 obstacle"),
                                                                    ("Decision and scope", "Keep private ceilings in pilot"), ("Counts", "5 of 8 (KPI-03)"),
                                                                    ("Contrary case", "CASE-0139, or tick “none observed”"), ("Alternatives", "Shared budget field"),
                                                                    ("Untested assumptions", "Groups > 6"), ("Next action and owner", "Research lead"),
                                                                    ("Review date", "22 Dec 2026"), ("Reopen if", "Withdrawals > 1")]])
              + wbtn("Save decision", None, True) + f'<p style="margin:0;color:{G["mid"]}">Blocked without a contrary case or “none observed”. Linked to snapshot S-07.</p>')
    log = table(["Date", "Decision", "Snapshot", "Review"], [["1 Dec", "Start pilot r1", "S-06", "15 Dec"]])
    return console("S-46", "research", "Decision log", "Recommendations are kept apart from authorised actions", form + log)


@reg("S-47", "Withdrawals", 820)
def s47():
    t = table(["Member", "Requested", "Source files", "Excerpts", "Indexes", "Pending jobs", "Briefs", "Backups"], [
        ["#52", "29 Nov", tag("Done"), tag("Done"), tag("Done"), tag("Done"), tag("Flagged: brief 24 Nov"), tag("Expires 29 Dec")],
        ["#61", "1 Dec", tag("Done"), tag("Error: retry"), tag("Waiting"), tag("Done"), "—", tag("Expires 31 Dec")]])
    return console("S-47", "research", "Withdrawals", "Reader access ends at once; every store completes", t
                   + f'<p style="margin:0;color:{G["mid"]}">Affected briefs are flagged on S-45.</p>', wbtn("Open affected brief", F("S-45")))
