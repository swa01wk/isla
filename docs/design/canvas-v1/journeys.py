"""Journey briefs: what each journey solves, its KPIs and moat, and its steps → screens.

Text is condensed from REQUIREMENTS.md (Value and defensibility, KPIs) and UI_DESIGN.md (Journey steps → screens).
"""
from lib import *
from data import F

# id, short name, who, problem, what Isla does, KPIs, moat (hypothesis · proof checkpoint), mobile keys, desktop-only keys
J = [
    ("J-01", "Publish and try", "Creator (P-01) records an outing; a reader (P-02, P-03) decides whether to try it",
     "A reader can't tell whether an outing is worth raising with friends: how long it takes, how old the information is, what it really cost (V-03). The creator wants to record it while it is fresh.",
     "An inspectable guide with the visit date, what the author spent and one firsthand tip. Try this starts a private plan from that exact version; nothing is posted.",
     ["KPI-02 First value: viewers who start a plan ÷ viewers", "KPI-10 Supply: repeat creators"],
     ("D-04 Creator supply sustains itself", "Repeat creators ÷ creators with a full window (no threshold set, Q-03)"),
     ["S-06", "S-07", "S-08", "S-09", "S-01", "S-02", "S-05", "S-05-sent"], []),
    ("J-02", "Fix the blocking stop", "Organizer (P-03) and invited guests (P-04)",
     "Plans stall on one stop that doesn't work for someone (V-01), and sorting it out in the group chat costs the organizer time and loses outings (V-02). Guests don't want to explain their finances to the group.",
     "A guest sets a private limit on that one stop, on a form or by telling the Companion privately in their own words. The Companion proposes at most two smallest changes (also when someone asks @Isla in the plan's chat), each guest sees privately whether it fits, and the organizer plus one other accept the same revision. The group talks it over in the plan's own chat, and Isla remembers only what people confirm.",
     ["KPI-03 Activation: groups reaching a first agreed revision", "KPI-05 Benefit over ordinary chat", "KPI-11 Guardrails: 0 private-data disclosures, 0 confirmation bypasses",
      "KPI-15 Conversation and memory (diagnostic, no target)"],
     ("D-01 Organizer utility drives voluntary return", "≥5 of 8 groups complete a first corroborated outing and ≥4 of 8 repeat within 28 days"),
     ["S-11", "S-12", "S-13", "S-14", "S-10", "S-10-map", "S-10-more", "S-15", "S-15-run", "S-16-run", "S-16", "S-16-blocked", "S-17", "S-17-agreed",
      "S-17-stale", "S-18", "S-21", "S-20", "S-19", "S-48", "S-48-mention", "S-48-limits", "S-49", "S-49-memory", "S-52", "S-52-group", "S-52-off", "S-30"], []),
    ("J-03", "On the day and after", "Participants (P-04) on the outing day",
     "On the day people need the agreed plan at a glance, with one hand, even on a weak connection. Afterwards each person should say what they actually did, privately and without pressure.",
     "A day view with the next stop, the agreed revision and an offline read-only copy; the plan's chat one tap away (offline: cached and read-only); alternatives when a venue is closed; a private Did you go? with separate offers to correct the guide or plan the next one.",
     ["KPI-04 Follow-through by arm", "KPI-06 First corroborated outing", "KPI-12 Weekly corroborated attendees"],
     ("D-01 Organizer utility drives voluntary return", "≥5 of 8 groups complete a first corroborated outing"),
     ["S-22", "S-22-offline", "S-23", "S-31", "S-24", "S-48-offline"], []),
    ("J-04", "A correction travels", "A participant who changed a stop (P-04); the organizer of a second group (P-03)",
     "The next group doesn't know which stop needed changing, and the person who knows doesn't want to expose their friends.",
     "An attributed correction of one stop, previewed with what stays private; a second organizer compares both routes and tries either.",
     ["KPI-09 Correction spread: shown both → chose it → went → tried the changed stop"],
     ("D-03 Firsthand corrections travel between groups", "1 complete example, then 2 organic chains from different creators and groups"),
     ["S-25", "S-26", "S-27"], []),
    ("J-05", "Plan the next one", "A former guest (P-04) with their own idea",
     "A guest who enjoyed the outing wants to start their own, without dragging the old group along or retyping everything.",
     "Plan the next one from a pasted link or note, or by talking it through with the Companion; the stops are checked before anything is created; a new plan the guest owns, with invites they choose. Or start a plan for the same group, which invites them to join and keeps the group's memory.",
     ["KPI-07 Voluntary repeat use", "KPI-08 Guest becomes organizer"],
     ("D-02 Guests become organizers", "≥2 former guests start an unprompted plan that gets a deliberate response within 7 days"),
     ["S-33", "S-28", "S-29-run", "S-29", "S-50-next", "S-32"], []),
    ("J-11", "Plan an outing alone", "Someone planning alone (P-03), before anyone else is involved",
     "Someone with an idea for a local outing wants to shape it before involving anyone, without pasting links or filling in stops one by one.",
     "Plan an outing opens a conversation with the Companion that drafts the stops as you talk. You check them, own revision 1, keep asking Isla privately, and invite people only when you want; then it becomes a group plan (J-02).",
     ["KPI-07 Voluntary repeat use", "KPI-15 Conversation and memory (diagnostic, no target)"],
     ("D-02 Guests become organizers", "≥2 former guests start an unprompted plan that gets a deliberate response within 7 days"),
     ["S-50-empty", "S-50", "S-50-unavailable", "S-10-solo", "S-49-solo"], []),
    ("J-09", "Report and moderation", "Anyone who sees a problem (P-04); the pilot operator (P-09)",
     "A person exposed by a guide needs it hidden fast, without explaining at length; the operator must decide with a record and stop anything harmful at once.",
     "One-tap reasons with instant hiding for personal details, for guides and for single chat messages (operators see only the reported message); a moderation queue, kill switches with a remediation check (including chat, Companion replies and memory), and the venue and guide supply tools behind proposals.",
     ["KPI-11 Guardrails: withdrawals, incidents, incorrect feasibility claims"],
     ("Trust (guardrail, not a moat)", "0 private-data disclosures is release-blocking"),
     ["S-04", "S-04-sent", "S-03", "S-03-invite", "S-48-actions", "S-51", "S-51-sent"], ["S-05-staff", "S-34", "S-35", "S-36", "S-37"],
     ["S-04", "S-04-sent", "S-03", "S-03-invite", "S-05-staff", "S-34", "S-35", "S-48-actions", "S-51", "S-51-sent", "S-36", "S-37"]),
    ("J-10", "Study setup", "Research lead (P-07)",
     "The study must be fixed before the first exposure, or nobody can tell Isla's effect from founder help.",
     "A frozen experiment card with assignment and decision rules, an enrolment overview with honest empty states, and a log of every offer and nudge.",
     ["KPI-05 Benefit over ordinary chat needs the paired, frozen comparison", "Every other KPI is read against this frozen study"],
     ("How D-01–D-03 get proven", "Decision rules frozen before the first exposure"),
     [], ["S-38", "S-39", "S-40"]),
    ("J-08", "Evidence to decision", "Research operator (P-07); product lead (P-08)",
     "Decisions need evidence that reproduces: both accounts of a disputed outing, agent suggestions kept as candidates, counts with denominators.",
     "Consent-checked intake, a case inbox and review with candidate codes, frozen snapshots and metrics, an evidence-linked brief and a decision log.",
     ["KPI-01 Discovery gate", "KPI-03–KPI-12 reported from frozen snapshots"],
     ("Decides investment in D-01–D-05", "Each decision cites a snapshot and a contrary case"),
     [], ["S-41", "S-42", "S-43", "S-44", "S-45", "S-46", "S-47"]),
]


def brief(j, device, steps, inv, file_for, w):
    jid, name, who, problem, does, kpis, moat, mob, deskonly = j[:9]
    rows = [s for s in steps if s["id"].startswith(jid + ".")]
    def chip(sid):
        return (f'<a href="{file_for(sid)}" style="display:inline-flex;padding:2px 8px;border-radius:6px;border:1px solid {T["border_strong"]};background:{T["surface"]};'
                f'color:{T["primary"]};font-size:13px;line-height:20px;font-weight:600;text-decoration:none;white-space:nowrap">{sid}</a>')
    trs = "".join(f'<li style="display:grid;grid-template-columns:72px 1fr;gap:8px;padding:6px 0;border-bottom:1px solid {T["border"]};font-size:14px;line-height:20px">'
                  f'<span class="tn" style="font-weight:600;color:{T["muted"]}">{s["id"][5:]}</span>'
                  f'<span>{esc(md_plain(s["text"]))} {" ".join(chip(x) for x in s["screens"])}'
                  + (f' {badge(s["agent"], "info")}' if s["agent"] != "—" else "") + "</span></li>" for s in rows)
    kp = "".join(f'<li style="margin:0 0 4px">{esc(k)}</li>' for k in kpis)
    dev = ("Phone browser, 360 px. How a guest opens the link from the group chat."
           if device == "mobile" else "Desktop browser, 1280 px. How creators and organizers work at a laptop" + ("; staff consoles are desktop only." if deskonly else "."))
    sec = lambda t: f'<p style="margin:0 0 6px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;font-weight:700;color:{T["subtle"]}">{t}</p>'
    grid = f'grid-template-columns:repeat(auto-fit,minmax(min(100%,{300 if w > 800 else 260}px),1fr))'
    return (f'<div style="width:{w}px;background:{T["surface"]};font-family:{BODY_FONT};color:{T["ink"]};padding:32px;display:flex;flex-direction:column;gap:20px;border-top:6px solid {T["primary"]}">'
            f'<div><p style="margin:0;font-size:13px;font-weight:700;color:{T["primary"]};letter-spacing:.06em;text-transform:uppercase">{"Mobile" if device == "mobile" else "Desktop"} · {jid}</p>'
            f'<h1 style="margin:4px 0 0;font-family:{HEAD_FONT};font-size:32px;line-height:40px">{name}</h1>'
            f'<p style="margin:6px 0 0;font-size:15px;line-height:22px;color:{T["muted"]}">{esc(who)} · {dev}</p></div>'
            f'<div style="display:grid;{grid};gap:16px">'
            f'<section style="background:{T["danger_bg"]};border-radius:12px;padding:16px">{sec("The problem")}<p style="margin:0;font-size:15px;line-height:22px">{esc(problem)}</p></section>'
            f'<section style="background:{T["agreed_bg"]};border-radius:12px;padding:16px">{sec("What Isla does")}<p style="margin:0;font-size:15px;line-height:22px">{esc(does)}</p></section></div>'
            f'<div style="display:grid;{grid};gap:16px">'
            f'<section style="border:1px solid {T["border"]};border-radius:12px;padding:16px">{sec("How we know it works")}<ul style="margin:0;padding-left:18px;font-size:14px;line-height:20px">{kp}</ul></section>'
            f'<section style="border:1px solid {T["border"]};border-radius:12px;padding:16px">{sec("Moat it builds")}<p style="margin:0;font-size:15px;line-height:22px;font-weight:600">{esc(moat[0])}</p>'
            f'<p style="margin:4px 0 0;font-size:14px;line-height:20px;color:{T["muted"]}">Proof: {esc(moat[1])}</p></section></div>'
            f'<section>{sec("Steps and screens")}<ol style="margin:0;padding:0;list-style:none">{trs}</ol></section>'
            f'<p style="margin:0;font-size:13px;line-height:20px;color:{T["subtle"]}">Screens follow {"to the right" if device == "mobile" else "below, three per row, left to right"} in this order. Press Play on any screen to click through. Grey notes trace each screen; blue notes describe an extra state of the screen before it.</p></div>')


def start_page(first_file):
    """Index: how to review, then Mobile and Desktop journeys side by side. first_file(jid, device) -> artboard file."""
    def card_(j, device):
        jid, name, who, problem, does, kpis, moat, mob, deskonly = j[:9]
        if device == "mobile" and not mob:
            return ""
        extra = " · incl. staff consoles" if device == "desktop" and deskonly else ""
        return (f'<a href="{first_file(jid, device)}" style="display:flex;flex-direction:column;gap:6px;padding:16px;border:1px solid {T["border"]};border-radius:12px;'
                f'background:{T["surface"]};color:{T["ink"]};text-decoration:none">'
                f'<span style="font-size:12px;font-weight:700;color:{T["primary"]};letter-spacing:.06em">{jid}{extra}</span>'
                f'<span style="font-family:{HEAD_FONT};font-size:19px;line-height:24px;font-weight:700">{name}</span>'
                f'<span style="font-size:14px;line-height:20px;color:{T["muted"]}">{esc(problem.split(". ")[0].rstrip("."))}.</span>'
                f'<span style="display:flex;gap:6px;flex-wrap:wrap">{badge(moat[0].split(" ")[0] if moat[0].startswith("D-") else ("Guardrail" if jid == "J-09" else "Evidence for D-01–D-05"), "agreed")}'
                + "".join(badge(k.split(" ")[0], "neutral") for k in kpis[:3]) + "</span></a>")
    colm = lambda device, title, sub: (f'<section style="display:flex;flex-direction:column;gap:12px">'
                                       f'<h2 style="margin:0;font-family:{HEAD_FONT};font-size:26px">{title}</h2><p style="margin:0;font-size:15px;color:{T["muted"]}">{sub}</p>'
                                       + "".join(card_(j, device) for j in J) + "</section>")
    steps_ = "".join(f'<li style="margin:0 0 6px">{x}</li>' for x in [
        "Pick <strong>Mobile</strong> or <strong>Desktop</strong>, then a journey. Pages are named “Mobile · J-02 …” and “Desktop · J-02 …”.",
        "Each page starts with a brief: the problem, what Isla does, how we'll know it works, and the moat it builds.",
        "Screens follow in step order. Press Play on the first one to click through the journey.",
        "Comment on any screen. Approve journey by journey."])
    legend = row(badge("Agreed", "agreed", "check"), badge("Proposed", "proposed"), badge("Only you see this", "private", "lock"),
                 badge("Companion run", "info"), badge("Over your limit", "danger", "x"), gap=8, wrap=True)
    return (f'<div style="min-height:100vh;background:{T["canvas"]};font-family:{BODY_FONT};color:{T["ink"]};padding:40px 24px">'
            f'<div style="max-width:1200px;margin:0 auto;display:flex;flex-direction:column;gap:28px">'
            f'<header><p style="margin:0;font-size:13px;letter-spacing:.06em;text-transform:uppercase;font-weight:700;color:{T["subtle"]}">Isla · screens v1 + CR-01 · client review</p>'
            f'<h1 style="margin:6px 0 0;font-family:{HEAD_FONT};font-size:44px;line-height:52px">Start here</h1>'
            f'<p style="margin:8px 0 0;font-size:18px;line-height:28px;color:{T["muted"]};max-width:820px">Isla is a responsive web app. Guests open it from a link on their phone; '
            f'creators, organizers and staff often use a laptop. The same journeys are shown twice: once on mobile, once on desktop.</p>'
            f'<p role="note" style="margin:12px 0 0;padding:12px 16px;border-radius:12px;background:{T["info_bg"]};color:{T["info"]};font-size:15px;line-height:22px;max-width:820px">'
            f'<strong>Updated 2 Dec 2026 for CR-01</strong> (chat, Companion conversation, memory): J-02, J-03, J-05 and J-09 are revised and back for review, '
            f'and J-11 Plan an outing alone is new. J-01, J-04, J-10 and J-08 are unchanged.</p></header>'
            f'<section style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:20px 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:20px">'
            f'<div><h2 style="margin:0 0 8px;font-size:17px">How to review</h2><ol style="margin:0;padding-left:20px;font-size:15px;line-height:22px">{steps_}</ol></div>'
            f'<div><h2 style="margin:0 0 8px;font-size:17px">Labels used on the screens</h2>{legend}'
            f'<p style="margin:12px 0 0;font-size:14px;line-height:20px;color:{T["muted"]}">All names, venues and prices are invented sample data for Indiranagar. '
            f'Full tables are on the last two pages: <a href="Journey-map.dc.html">Reference · journey map</a> and <a href="What-it-solves.dc.html">Reference · what it solves</a>.</p></div></section>'
            f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:28px;align-items:start">'
            + colm("mobile", "Mobile journeys", "Phone browser, 360 px. Participant journeys.")
            + colm("desktop", "Desktop journeys", "Desktop browser, 1280 px. Participant journeys plus the ops and research consoles.")
            + "</div></div></div>")
