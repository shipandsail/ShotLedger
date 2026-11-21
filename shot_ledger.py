"""Shot Ledger: keep a plain-text injection log in Sublime Text, with site rotation and a shot-day countdown.
Logging only: it never recommends or calculates doses. More: https://bluedoseapp.com/features/injection-site-rotation-app/"""
import datetime
import re
import sublime
import sublime_plugin

SITES = ["Abdomen, left", "Abdomen, right", "Thigh, left", "Thigh, right", "Upper arm, left", "Upper arm, right"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def next_site(history):
    last = {}
    for i, s in enumerate(history):
        last[s] = i
    return sorted(SITES, key=lambda s: last.get(s, -1))[0]


def sites_in(text):
    pattern = "|".join(re.escape(s) for s in SITES)
    return re.findall(pattern, text)


class ShotLedgerInsertEntryCommand(sublime_plugin.TextCommand):
    """Insert a log line with today's date and the least recently used site found in this file."""

    def run(self, edit):
        text = self.view.substr(sublime.Region(0, self.view.size()))
        site = next_site(sites_in(text))
        line = "%s | medication: | dose (as prescribed): | site: %s | side effects: | notes:\n" % (datetime.date.today().isoformat(), site)
        for r in self.view.sel():
            self.view.insert(edit, r.begin(), line)


class ShotLedgerCountdownCommand(sublime_plugin.WindowCommand):
    """Pick your weekly shot day and see how many days are left."""

    def run(self):
        self.window.show_quick_panel(DAYS, self.done)

    def done(self, i):
        if i < 0:
            return
        n = (i - datetime.date.today().weekday()) % 7
        sublime.status_message("Shot Ledger: " + ("shot day is today" if n == 0 else "%d day%s until %s" % (n, "" if n == 1 else "s", DAYS[i])))
