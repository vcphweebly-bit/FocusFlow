"""Pre-Board 2 live exam countdown — desktop tracker with enhanced visuals."""

from __future__ import annotations

import math
import sys
from datetime import datetime, timedelta
from pathlib import Path

import tkinter as tk
from tkinter import font as tkfont

EXAMS = [
    ("Mathematics", datetime(2026, 12, 14, 9, 0, 0)),
    ("English", datetime(2026, 12, 16, 9, 0, 0)),
    ("Computer Science", datetime(2026, 12, 18, 9, 0, 0)),
    ("Artificial Intelligence", datetime(2026, 12, 19, 9, 0, 0)),
    ("Physics", datetime(2027, 1, 12, 9, 0, 0)),
    ("Chemistry", datetime(2027, 1, 15, 9, 0, 0)),
]

# Theme
BG_DARK = "#0b1220"
BG_MID = "#111827"
CARD_BG = "#1a2332"
CARD_BORDER = "#2d3a4f"
ACCENT = "#38bdf8"
ACCENT_GLOW = "#0ea5e9"
URGENT = "#fb7185"
URGENT_DIM = "#fda4af"
SUCCESS = "#4ade80"
TEXT_MAIN = "#f1f5f9"
TEXT_DIM = "#64748b"

FIRST_EXAM = min(dt for _, dt in EXAMS)
WINDOW_W = 480
WINDOW_H = 620
APP_VERSION = "1.0.1"


def resource_path(relative: str) -> Path:
    """Resolve bundled assets when frozen with PyInstaller."""
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / relative


def format_delta(td: timedelta) -> str:
    total_seconds = int(td.total_seconds())
    if total_seconds <= 0:
        return "DONE / IN PROGRESS"
    days, rem = divmod(total_seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, seconds = divmod(rem, 60)
    return f"{days:02d}d : {hours:02d}h : {minutes:02d}m : {seconds:02d}s"


def lerp_color(a: str, b: str, t: float) -> str:
    """Blend two #RRGGBB hex colors."""
    t = max(0.0, min(1.0, t))
    ar, ag, ab = int(a[1:3], 16), int(a[3:5], 16), int(a[5:7], 16)
    br, bg, bb = int(b[1:3], 16), int(b[3:5], 16), int(b[5:7], 16)
    r = int(ar + (br - ar) * t)
    g = int(ag + (bg - ag) * t)
    bl = int(ab + (bb - ab) * t)
    return f"#{r:02x}{g:02x}{bl:02x}"


class GlowCard(tk.Frame):
    """Rounded card with optional accent top stripe."""

    def __init__(
        self,
        parent: tk.Misc,
        *,
        accent: str | None = None,
        **kwargs,
    ) -> None:
        super().__init__(parent, bg=BG_DARK, **kwargs)
        self.inner = tk.Frame(self, bg=CARD_BG, highlightthickness=1, highlightbackground=CARD_BORDER)
        self.inner.pack(fill="both", expand=True, padx=1, pady=1)
        if accent:
            stripe = tk.Frame(self.inner, bg=accent, height=3)
            stripe.pack(fill="x")
        self.body = tk.Frame(self.inner, bg=CARD_BG, padx=16, pady=12)
        self.body.pack(fill="both", expand=True)


class CountdownApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Pre-Board 2 Live Countdown")
        self.root.geometry(f"{WINDOW_W}x{WINDOW_H}")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_DARK)

        icon_path = resource_path("assets/app_icon.png")
        if icon_path.is_file():
            self._icon_img = tk.PhotoImage(file=str(icon_path))
            self.root.iconphoto(True, self._icon_img)

        self.bg_canvas = tk.Canvas(root, width=WINDOW_W, height=WINDOW_H, highlightthickness=0, bd=0)
        self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)

        self.shell = tk.Frame(root, bg=BG_DARK)
        self.shell.place(x=0, y=0, relwidth=1, relheight=1)

        self._draw_background()
        self.shell.lift()

        title_font = tkfont.Font(family="Segoe UI", size=14, weight="bold")
        mono_lg = tkfont.Font(family="Consolas", size=20, weight="bold")
        mono_md = tkfont.Font(family="Consolas", size=18, weight="bold")
        mono_sm = tkfont.Font(family="Consolas", size=10, weight="bold")

        header = tk.Frame(self.shell, bg=BG_DARK)
        header.pack(fill="x", padx=20, pady=(18, 4))

        tk.Label(
            header,
            text="PRE-BOARD 2",
            font=title_font,
            fg=ACCENT,
            bg=BG_DARK,
        ).pack(side="left")
        tk.Label(
            header,
            text="  LIVE COUNTDOWN",
            font=("Segoe UI", 11),
            fg=TEXT_DIM,
            bg=BG_DARK,
        ).pack(side="left")

        self.pin_var = tk.BooleanVar(value=False)
        pin_chk = tk.Checkbutton(
            header,
            text="Always on Top",
            variable=self.pin_var,
            command=self.toggle_pin,
            font=("Segoe UI", 9),
            fg=TEXT_DIM,
            bg=BG_DARK,
            selectcolor=CARD_BG,
            activebackground=BG_DARK,
            activeforeground=TEXT_MAIN,
        )
        pin_chk.pack(side="right")

        self.clock_lbl = tk.Label(
            self.shell,
            text="",
            font=("Segoe UI", 10),
            fg=TEXT_DIM,
            bg=BG_DARK,
        )
        self.clock_lbl.pack(anchor="w", padx=20)

        day_card = GlowCard(self.shell)
        day_card.pack(fill="x", padx=20, pady=(14, 6))
        tk.Label(
            day_card.body,
            text="AAJ KA DIN KHATAM HONE MEIN",
            font=("Segoe UI", 9, "bold"),
            fg=TEXT_DIM,
            bg=CARD_BG,
        ).pack(anchor="w")
        self.day_left_lbl = tk.Label(
            day_card.body,
            text="",
            font=mono_md,
            fg=URGENT,
            bg=CARD_BG,
        )
        self.day_left_lbl.pack(anchor="w", pady=(6, 2))
        self.day_bar = tk.Canvas(day_card.body, height=6, bg=CARD_BG, highlightthickness=0)
        self.day_bar.pack(fill="x", pady=(8, 0))
        self._day_bar_w = WINDOW_W - 72

        next_card = GlowCard(self.shell, accent=ACCENT_GLOW)
        next_card.pack(fill="x", padx=20, pady=(6, 10))
        self.next_ring = tk.Canvas(next_card.body, width=120, height=120, bg=CARD_BG, highlightthickness=0)
        self.next_ring.pack(side="right", padx=(8, 0))
        next_text = tk.Frame(next_card.body, bg=CARD_BG)
        next_text.pack(side="left", fill="both", expand=True)
        self.next_title_lbl = tk.Label(
            next_text,
            text="NEXT EXAM",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT,
            bg=CARD_BG,
        )
        self.next_title_lbl.pack(anchor="w")
        self.next_timer_lbl = tk.Label(
            next_text,
            text="",
            font=mono_lg,
            fg=TEXT_MAIN,
            bg=CARD_BG,
        )
        self.next_timer_lbl.pack(anchor="w", pady=(6, 0))
        self.next_subtitle_lbl = tk.Label(
            next_text,
            text="",
            font=("Segoe UI", 9),
            fg=TEXT_DIM,
            bg=CARD_BG,
        )
        self.next_subtitle_lbl.pack(anchor="w", pady=(4, 0))

        list_frame = tk.Frame(self.shell, bg=BG_DARK)
        list_frame.pack(fill="both", expand=True, padx=20, pady=(0, 18))
        tk.Label(
            list_frame,
            text="ALL EXAMS (9:00 AM)",
            font=("Segoe UI", 9, "bold"),
            fg=TEXT_DIM,
            bg=BG_DARK,
        ).pack(anchor="w", pady=(0, 8))

        self.exam_rows: list[tuple[datetime, tk.Label, tk.Canvas]] = []
        for subject, exam_dt in EXAMS:
            row_wrap = GlowCard(list_frame)
            row_wrap.pack(fill="x", pady=3)
            row = row_wrap.body
            left = tk.Frame(row, bg=CARD_BG)
            left.pack(side="left", fill="x", expand=True)
            tk.Label(
                left,
                text=subject,
                font=("Segoe UI", 10, "bold"),
                fg=TEXT_MAIN,
                bg=CARD_BG,
            ).pack(anchor="w")
            tk.Label(
                left,
                text=exam_dt.strftime("%a, %d %b %Y"),
                font=("Segoe UI", 8),
                fg=TEXT_DIM,
                bg=CARD_BG,
            ).pack(anchor="w")
            right = tk.Frame(row, bg=CARD_BG)
            right.pack(side="right")
            timer_lbl = tk.Label(
                right,
                text="",
                font=mono_sm,
                fg=ACCENT,
                bg=CARD_BG,
            )
            timer_lbl.pack(anchor="e")
            mini = tk.Canvas(right, width=100, height=4, bg=CARD_BG, highlightthickness=0)
            mini.pack(anchor="e", pady=(4, 0))
            self.exam_rows.append((exam_dt, timer_lbl, mini))

        self._pulse = 0
        self._next_exam_span = (EXAMS[-1][1] - FIRST_EXAM).total_seconds() or 1.0
        self.update_timers()

    def _draw_background(self) -> None:
        w, h = WINDOW_W, WINDOW_H
        self.bg_canvas.delete("bg")
        steps = 48
        for i in range(steps):
            t = i / max(steps - 1, 1)
            color = lerp_color(BG_DARK, BG_MID, t * 0.65)
            y0 = int(h * i / steps)
            y1 = int(h * (i + 1) / steps) + 1
            self.bg_canvas.create_rectangle(0, y0, w, y1, fill=color, outline="", tags="bg")

        # Subtle accent orbs
        for cx, cy, r, alpha in [(60, 120, 90, ACCENT), (420, 480, 110, ACCENT_GLOW), (400, 80, 50, URGENT_DIM)]:
            self.bg_canvas.create_oval(
                cx - r,
                cy - r,
                cx + r,
                cy + r,
                fill="",
                outline=alpha,
                width=1,
                tags="bg",
            )

        # Grid dots
        for x in range(0, w, 24):
            for y in range(0, h, 24):
                self.bg_canvas.create_oval(x, y, x + 1, y + 1, fill="#1e293b", outline="", tags="bg")

    def toggle_pin(self) -> None:
        self.root.attributes("-topmost", self.pin_var.get())

    def _draw_day_bar(self, fraction: float) -> None:
        self.day_bar.delete("all")
        w = self._day_bar_w
        h = 6
        self.day_bar.config(width=w, height=h)
        track = CARD_BORDER
        fill = lerp_color(ACCENT, URGENT, fraction)
        self.day_bar.create_rectangle(0, 0, w, h, fill=track, outline="")
        self.day_bar.create_rectangle(0, 0, int(w * fraction), h, fill=fill, outline="")

    def _draw_ring(self, fraction: float, urgent: bool) -> None:
        self.next_ring.delete("all")
        pad = 8
        x0, y0, x1, y1 = pad, pad, 120 - pad, 120 - pad
        self.next_ring.create_arc(x0, y0, x1, y1, start=90, extent=-360, style=tk.ARC, width=8, outline=CARD_BORDER)
        color = URGENT if urgent else ACCENT
        if urgent:
            pulse = 0.85 + 0.15 * math.sin(self._pulse * 0.12)
            color = lerp_color(URGENT_DIM, URGENT, pulse)
        self.next_ring.create_arc(
            x0,
            y0,
            x1,
            y1,
            start=90,
            extent=-360 * fraction,
            style=tk.ARC,
            width=8,
            outline=color,
        )
        pct = int(fraction * 100)
        self.next_ring.create_text(
            60,
            52,
            text=f"{pct}%",
            fill=TEXT_MAIN,
            font=("Segoe UI", 14, "bold"),
        )
        self.next_ring.create_text(60, 72, text="prepared", fill=TEXT_DIM, font=("Segoe UI", 8))

    def _draw_exam_mini_bar(self, canvas: tk.Canvas, fraction: float, done: bool) -> None:
        canvas.delete("all")
        w, h = 100, 4
        canvas.create_rectangle(0, 0, w, h, fill=CARD_BORDER, outline="")
        if done:
            canvas.create_rectangle(0, 0, w, h, fill=SUCCESS, outline="")
        else:
            canvas.create_rectangle(0, 0, int(w * (1 - fraction)), h, fill=ACCENT, outline="")

    def update_timers(self) -> None:
        now = datetime.now()
        self.clock_lbl.config(text=now.strftime("%A, %d %b %Y  |  %I:%M:%S %p"))

        seconds_in_day = 86400
        midnight = (now + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
        day_left = midnight - now
        day_elapsed_frac = 1.0 - (day_left.total_seconds() / seconds_in_day)
        self.day_left_lbl.config(text=format_delta(day_left))
        self._draw_day_bar(day_elapsed_frac)

        upcoming = [(sub, dt) for sub, dt in EXAMS if dt > now]
        if upcoming:
            next_sub, next_dt = upcoming[0]
            remaining = next_dt - now
            self.next_title_lbl.config(text=f"NEXT UP: {next_sub.upper()}")
            self.next_timer_lbl.config(text=format_delta(remaining))
            self.next_subtitle_lbl.config(text=next_dt.strftime("%A, %d %b · 9:00 AM"))
            span = max((next_dt - FIRST_EXAM).total_seconds(), 1.0)
            frac = min(1.0, max(0.0, 1.0 - remaining.total_seconds() / span))
            urgent = remaining.total_seconds() < 72 * 3600
            self._draw_ring(frac, urgent)
            if urgent:
                self.next_timer_lbl.config(fg=URGENT)
            else:
                self.next_timer_lbl.config(fg=TEXT_MAIN)
        else:
            self.next_title_lbl.config(text="STATUS")
            self.next_timer_lbl.config(text="ALL EXAMS COMPLETED!", fg=SUCCESS)
            self.next_subtitle_lbl.config(text="Great work — season complete.")
            self._draw_ring(1.0, False)

        for exam_dt, lbl, mini in self.exam_rows:
            remaining = exam_dt - now
            done = remaining.total_seconds() <= 0
            lbl.config(
                text=format_delta(remaining),
                fg=TEXT_DIM if done else ACCENT,
            )
            total = max((exam_dt - FIRST_EXAM).total_seconds(), 1.0)
            frac = min(1.0, max(0.0, remaining.total_seconds() / total))
            self._draw_exam_mini_bar(mini, frac, done)

        self._pulse += 1
        self.root.after(1000, self.update_timers)


def main() -> None:
    root = tk.Tk()
    CountdownApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()