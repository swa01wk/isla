"""Synthetic Indiranagar data shared by every screen. No real people; venue names are invented."""
from lib import *

GUIDE_TITLE = "A slow Sunday in Indiranagar"
CREATOR = "Ananya R."
VISITED = "Sun 23 Nov 2026"
PLAN_TITLE = "Sunday in Indiranagar"
PLAN_DATE = "Sun 7 Dec"
F = lambda sid: {
    "S-01": "S-01-explore", "S-02": "S-02-experience", "S-03": "S-03-unavailable", "S-04": "S-04-report",
    "S-05": "S-05-sign-in", "S-06": "S-06-my-guides", "S-07": "S-07-guide-editor", "S-08": "S-08-publication-preview",
    "S-09": "S-09-guide-activity", "S-10": "S-10-plan", "S-11": "S-11-share-invite", "S-12": "S-12-constraints",
    "S-13": "S-13-invite-join", "S-14": "S-14-recovery-link", "S-15": "S-15-id-go-if", "S-16": "S-16-proposal",
    "S-17": "S-17-respond-confirm", "S-18": "S-18-group", "S-19": "S-19-history", "S-20": "S-20-edit-stops",
    "S-21": "S-21-close-plan", "S-22": "S-22-day-view", "S-23": "S-23-did-you-go", "S-24": "S-24-outcome-form",
    "S-25": "S-25-correction-draft", "S-26": "S-26-correction-preview", "S-27": "S-27-compare-routes",
    "S-28": "S-28-plan-next", "S-29": "S-29-review-stops", "S-30": "S-30-inbox", "S-31": "S-31-privacy",
    "S-32": "S-32-preferences", "S-33": "S-33-my-plans", "S-34": "S-34-moderation", "S-35": "S-35-controls",
    "S-36": "S-36-venues", "S-37": "S-37-guide-supply", "S-38": "S-38-study-setup", "S-39": "S-39-study-overview",
    "S-40": "S-40-study-operations", "S-41": "S-41-intake", "S-42": "S-42-case-inbox", "S-43": "S-43-case-detail",
    "S-44": "S-44-metrics", "S-45": "S-45-brief", "S-46": "S-46-decisions", "S-47": "S-47-withdrawals",
    "S-48": "S-48-group-chat", "S-49": "S-49-companion-chat", "S-50": "S-50-plan-an-outing", "S-51": "S-51-report-message",
    "S-52": "S-52-memory",
}[sid] + ".dc.html"
V = lambda name: name + ".dc.html"  # variant artboard

OSRM = "Travel times: OSRM, © OpenStreetMap contributors"


def guide_route(stale=False):
    return route(
        stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast · 100 Feet Road · 45 min", "What I spent on 23 Nov: ₹180"),
        leg("Walk 6 min · 450 m"),
        stop(2, "12th Main murals to Defence Colony Park", "9:30 am", "Walk and sit · 50 min · step-free path: unknown",
             "Free"),
        leg("Walk 8 min · 600 m"),
        stop(3, "Roastery Lane", "10:30 am", "Coffee tasting flight · 60 min", "What I spent on 23 Nov: ₹650"),
        leg("Auto 12 min · about ₹70–90"),
        stop(4, "Paper Kite Books", "11:45 am", "Browse · CMH Road · 40 min · opening hours: unknown on Sundays",
             "What I spent on 23 Nov: ₹220"),
    )


def plan_route(agreed=True, proposal=False, kaapi=False):
    """The workspace's ordered route. kaapi=True means revision 2 (Kaapi Katte agreed)."""
    third = (stop(3, "Kaapi Katte", "10:30 am", "Filter coffee · 12th Main · 30 min · hours checked 2 days ago",
                  "₹120–160 per person", tag=badge("Agreed: rev 2", "agreed", "check"))
             if kaapi else
             stop(3, "Roastery Lane", "10:30 am", "Coffee tasting flight · 60 min", "₹600–700 per person",
                  tag=badge("1 condition", "private", "lock") if proposal else ""))
    return route(
        stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast · 100 Feet Road · 45 min", "₹160–220 per person"),
        leg("Walk 6 min"),
        stop(2, "12th Main murals to Defence Colony Park", "9:30 am", "Walk · 50 min · step-free path: unknown", "Free"),
        leg("Walk 8 min" if not kaapi else "Walk 5 min"),
        third,
        leg("Auto 12 min · ₹70–90" if not kaapi else "Auto 14 min · ₹70–90"),
        stop(4, "Paper Kite Books", "11:45 am" if not kaapi else "11:20 am", "Browse · 40 min · Sunday hours: unknown",
             "₹0–250 per person"),
    )


MEMBERS = ["Rohan (organizer)", "Meera", "Kabir", "Divya", "Arjun"]
