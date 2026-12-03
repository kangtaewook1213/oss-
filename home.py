"""홈 화면: 달력과 선택한 날짜의 할 일 / 칼로리 / 인바디 요약.

세 기능을 한 화면에 모아 보여주므로 어느 기능 파일에도 속하지 않는다.
각 기능의 저장, 계산, 화면 조각은 해당 기능 파일의 함수를 불러 쓴다.
"""
import calendar
import tkinter as tk
from datetime import date, timedelta

import body_tracker
import calorie_diary
import daily_todo
import ui
import weekly_summary as ws

CALENDAR_HEAD = ["일", "월", "화", "수", "목", "금", "토"]   # 달력 열 순서 (일요일 시작)


def record_marks():
    """달력에 찍을 표시. {날짜: [(색, 채움 여부), ...]}"""
    marks = {}
    for record in ws.load_calorie_records():
        marks.setdefault(record["date"], {})["calorie"] = True
    for todo in ws.load_todo_records():
        day = marks.setdefault(todo["date"], {})
        day["todo_done"] = day.get("todo_done", True) and todo["done"]
    for record in body_tracker.read_body_records():
        try:
            marks.setdefault(date.fromisoformat(record["date"]), {})["body"] = True
        except ValueError:
            continue
    result = {}
    for day, found in marks.items():
        dots = []
        if "todo_done" in found:
            dots.append((ui.COLOR_TODO, found["todo_done"]))
        if found.get("calorie"):
            dots.append((ui.COLOR_INTAKE, True))
        if found.get("body"):
            dots.append((ui.COLOR_BODY, True))
        result[day] = dots
    return result


class CalendarView(tk.Canvas):
    """월 달력. 날짜를 누르면 app.select(날짜)를 부른다."""

    def __init__(self, parent, app, marks):
        super().__init__(parent, bg=parent["bg"], highlightthickness=0, cursor="hand2")
        self.app, self.marks = app, marks
        self.hover = None
        weeks = calendar.Calendar(firstweekday=6).monthdatescalendar(app.view_year,
                                                                     app.view_month)
        while len(weeks) < 6:       # 항상 6주를 그려 달마다 높이가 바뀌지 않게 한다
            last = weeks[-1][-1]
            weeks.append([last + timedelta(days=i) for i in range(1, 8)])
        self.weeks = weeks
        self.bind("<Configure>", lambda event: self.draw())
        self.bind("<Motion>", self.on_motion)
        self.bind("<Leave>", lambda event: self.set_hover(None))
        self.bind("<Button-1>", self.on_click)

    def layout(self):
        head = ui.px(30)
        return head, self.winfo_width() / 7, (self.winfo_height() - head) / 6

    def day_at(self, x, y):
        head, cell_w, cell_h = self.layout()
        if y < head or cell_w <= 0 or cell_h <= 0:
            return None
        row, column = int((y - head) // cell_h), int(x // cell_w)
        if 0 <= row < 6 and 0 <= column < 7:
            return self.weeks[row][column]
        return None

    def set_hover(self, day):
        if day != self.hover:
            self.hover = day
            self.draw()

    def on_motion(self, event):
        self.set_hover(self.day_at(event.x, event.y))

    def on_click(self, event):
        day = self.day_at(event.x, event.y)
        if day:
            self.app.select(day)

    def draw(self):
        self.delete("all")
        head, cell_w, cell_h = self.layout()
        if cell_w < ui.px(20) or cell_h < ui.px(20):
            return
        today, selected = date.today(), self.app.selected

        for column, name in enumerate(CALENDAR_HEAD):
            color = (ui.COLOR_DANGER if column == 0 else ui.COLOR_BURN if column == 6
                     else ui.COLOR_MUTED)
            self.create_text(cell_w * (column + 0.5), head / 2, text=name,
                             font=ui.FONTS["small"], fill=color)

        for row, week in enumerate(self.weeks):
            for column, day in enumerate(week):
                x0, y0 = cell_w * column, head + cell_h * row
                inside = day.month == self.app.view_month
                gap = ui.px(3)
                if day == selected:
                    ui.round_rect(self, x0 + gap, y0 + gap, x0 + cell_w - gap, y0 + cell_h - gap,
                                  ui.px(10), fill=ui.COLOR_PRIMARY_SOFT, outline=ui.COLOR_PRIMARY,
                                  width=ui.px(1.5))
                elif day == self.hover:
                    ui.round_rect(self, x0 + gap, y0 + gap, x0 + cell_w - gap, y0 + cell_h - gap,
                                  ui.px(10), fill=ui.COLOR_HOVER, outline=ui.COLOR_HOVER)

                center_x, number_y = x0 + cell_w / 2, y0 + cell_h * 0.38
                if day == today:
                    radius = min(ui.px(15), cell_h * 0.3)
                    self.create_oval(center_x - radius, number_y - radius, center_x + radius,
                                     number_y + radius, fill=ui.COLOR_PRIMARY,
                                     outline=ui.COLOR_PRIMARY)
                    color, font = "#ffffff", ui.FONTS["day_bold"]
                else:
                    font = ui.FONTS["day"]
                    if not inside:
                        color = ui.COLOR_FAINT
                    elif column == 0:
                        color = ui.COLOR_DANGER
                    elif column == 6:
                        color = ui.COLOR_BURN
                    else:
                        color = ui.COLOR_TEXT
                self.create_text(center_x, number_y, text=str(day.day), font=font, fill=color)

                dots = self.marks.get(day, [])
                radius, spacing = ui.px(3), ui.px(11)
                dot_y = y0 + cell_h * 0.76
                first = center_x - spacing * (len(dots) - 1) / 2
                for index, (dot_color, filled) in enumerate(dots):
                    x = first + spacing * index
                    if not inside:
                        dot_color = ui.COLOR_FAINT
                    self.create_oval(x - radius, dot_y - radius, x + radius, dot_y + radius,
                                     fill=dot_color if filled else self["bg"],
                                     outline=dot_color, width=ui.px(1.5))


def build_home(app, parent):
    today = date.today()
    hour = app.now().hour
    greeting = "좋은 아침이에요" if hour < 12 else "좋은 오후예요" if hour < 18 else "좋은 저녁이에요"
    ui.page_header(app, parent, greeting,
                   f"오늘은 {today.year}년 {ui.format_day(today)}입니다. 날짜를 눌러 기록을 확인하세요.")

    week = ws.weekly_summary(ws.load_calorie_records(), ws.load_todo_records(), today)
    cal, todo = week["calorie"], week["todo"]
    active_days = sum(1 for day in week["daily"] if day["intake"] or day["burn"])
    ui.tile_row(parent, [
        dict(title="이번 주 섭취", value=f"{cal['intake']:,}", unit="kcal",
             color=ui.COLOR_INTAKE, note=f"{active_days}일 기록"),
        dict(title="이번 주 소모", value=f"{cal['burn']:,}", unit="kcal",
             color=ui.COLOR_BURN, note="운동으로 소모"),
        dict(title="순 칼로리", value=f"{cal['net']:+,}", unit="kcal",
             color=ui.COLOR_PRIMARY, note="섭취 − 소모"),
        dict(title="할 일 완료율", value=f"{todo['rate']}", unit="%",
             color=ui.COLOR_TODO, note=f"{todo['total']}개 중 {todo['done']}개 완료"),
    ]).pack(fill="x", pady=(0, 14))

    main = ui.frame(parent)
    main.pack(fill="both", expand=True)
    side = ui.frame(main, width=ui.px(350))
    side.pack(side="right", fill="y", padx=(14, 0))
    side.pack_propagate(False)

    outer, body = ui.card(main)
    outer.pack(side="left", fill="both", expand=True)
    head = ui.frame(body)
    head.pack(fill="x", pady=(0, 8))
    ui.button(head, "‹", lambda: app.move_month(-1), "soft", padx=12, pady=1,
              font=ui.FONTS["arrow"]).pack(side="left")
    ui.label(head, f"{app.view_year}년 {app.view_month}월", "title", width=12).pack(side="left")
    ui.button(head, "›", lambda: app.move_month(1), "soft", padx=12, pady=1,
              font=ui.FONTS["arrow"]).pack(side="left")
    # 오늘 버튼 (#65): 오늘이 속한 달로 이동하고 오늘 날짜를 선택한다.
    ui.button(head, "오늘", lambda: app.select(today), "soft", padx=12,
              pady=4).pack(side="left", padx=(10, 0), fill="y")
    for text, color in (("인바디", ui.COLOR_BODY), ("칼로리", ui.COLOR_INTAKE),
                        ("할 일", ui.COLOR_TODO)):
        ui.label(head, text, "small").pack(side="right", padx=(3, 8))
        dot = tk.Canvas(head, width=ui.px(8), height=ui.px(8), bg=head["bg"], highlightthickness=0)
        dot.create_oval(1, 1, ui.px(8) - 1, ui.px(8) - 1, fill=color, outline=color)
        dot.pack(side="right")
    CalendarView(body, app, record_marks()).pack(fill="both", expand=True)

    build_day_panel(app, side)


def build_day_panel(app, parent):
    """홈 화면 오른쪽: 선택한 날짜의 할 일, 칼로리, 인바디 요약"""
    day = app.selected
    outer, body = ui.card(parent)
    outer.pack(fill="both", expand=True)

    head = ui.frame(body)
    head.pack(fill="x")
    ui.label(head, ui.format_day(day), "title").pack(side="left")
    if day == date.today():
        tk.Label(head, text="오늘", font=ui.FONTS["small"], bg=ui.COLOR_PRIMARY_SOFT,
                 fg=ui.COLOR_PRIMARY, padx=8, pady=1).pack(side="left", padx=8)

    # --- 할 일 ---
    todos = daily_todo.load_todos(day)
    done = sum(1 for todo in todos if todo["done"])
    section_head(body, "할 일", ui.COLOR_TODO, lambda: app.show("todo"))
    summary = ui.frame(body)
    summary.pack(fill="x")
    ui.ring(summary, round(done / len(todos) * 100) if todos else 0, size=50, width=6,
            color=ui.COLOR_TODO).pack(side="left")
    text = ui.frame(summary)
    text.pack(side="left", padx=12)
    ui.label(text, f"{len(todos)}개 중 {done}개 완료" if todos else "등록된 할 일이 없어요",
             "bold").pack(anchor="w")
    ui.label(text, "항목을 누르면 완료로 바뀝니다" if todos else "아래에 바로 추가해 보세요",
             "small").pack(anchor="w")

    shown = todos[:4]
    for todo in shown:
        daily_todo.todo_row(app, body, day, todos, todo, compact=True)
    if len(todos) > len(shown):
        ui.link(body, f"+ {len(todos) - len(shown)}개 더 보기",
                lambda: app.show("todo")).pack(anchor="w", pady=(4, 0))

    add = ui.frame(body)
    add.pack(fill="x", pady=(8, 0))
    title = tk.StringVar(master=body)
    box = ui.entry(add, title)
    box.pack(side="left", fill="x", expand=True, ipady=5)
    box.bind("<Return>", lambda event: daily_todo.add_todo(app, day, todos, title.get()))
    ui.button(add, "추가", lambda: daily_todo.add_todo(app, day, todos, title.get()), "soft",
              pady=5).pack(side="left", padx=(6, 0))
    app.autofocus(box)

    # --- 칼로리 ---
    totals = calorie_diary.calculate_daily_calorie(day)
    section_head(body, "칼로리", ui.COLOR_INTAKE, lambda: app.show("calorie"))
    row = ui.frame(body)
    row.pack(fill="x")
    for column, (name, value, color) in enumerate((
            ("섭취", f"{totals['intake']:,}", ui.COLOR_INTAKE),
            ("소모", f"{totals['burn']:,}", ui.COLOR_BURN),
            ("순", f"{totals['net']:+,}", ui.COLOR_TEXT))):
        cell = ui.frame(row)
        cell.grid(row=0, column=column, sticky="w")
        row.columnconfigure(column, weight=1, uniform="kcal")
        ui.label(cell, name, "small").pack(anchor="w")
        ui.label(cell, value, "title", color=color).pack(anchor="w")
    balance_bar(body, totals["intake"], totals["burn"]).pack(fill="x", pady=(6, 0))

    # --- 인바디 ---
    record = body_tracker.body_record_for_date(day)
    section_head(body, "인바디", ui.COLOR_BODY, lambda: app.show("body"))
    if record:
        bmi = body_tracker.calculate_bmi(record["height_cm"], record["weight_kg"])
        category = body_tracker.bmi_category(bmi)
        ui.label(body, f"체중 {record['weight_kg']:g} kg  ·  BMI {bmi} ({category})",
                 "bold").pack(anchor="w")
        ui.label(body, f"골격근량 {record['skeletal_muscle_mass_kg']:g} kg  ·  "
                 f"체지방률 {record['body_fat_percentage']:g}%", "small").pack(anchor="w")
    else:
        ui.label(body, "이 날짜의 인바디 기록이 없어요", "small").pack(anchor="w")


def section_head(parent, title, color, on_open):
    ui.divider(parent).pack(fill="x", pady=(14, 10))
    head = ui.frame(parent)
    head.pack(fill="x", pady=(0, 8))
    tk.Frame(head, bg=color, width=ui.px(4), height=ui.px(14)).pack(side="left", padx=(0, 8))
    ui.label(head, title, "h2").pack(side="left")
    ui.link(head, "열기 ›", on_open).pack(side="right")


def balance_bar(parent, intake, burn):
    """섭취와 소모의 비율을 보여주는 얇은 막대"""
    canvas = tk.Canvas(parent, height=ui.px(8), bg=parent["bg"], highlightthickness=0)

    def draw(event=None):
        canvas.delete("all")
        width, height = canvas.winfo_width(), canvas.winfo_height()
        ui.round_rect(canvas, 0, 0, width, height, height / 2, fill=ui.COLOR_TRACK,
                      outline=ui.COLOR_TRACK)
        total = intake + burn
        if total <= 0 or width < 20:
            return
        split = width * intake / total
        if intake:
            ui.round_rect(canvas, 0, 0, max(split, height), height, height / 2,
                          fill=ui.COLOR_INTAKE, outline=ui.COLOR_INTAKE)
        if burn:
            ui.round_rect(canvas, min(split + ui.px(2), width - height), 0, width, height,
                          height / 2, fill=ui.COLOR_BURN, outline=ui.COLOR_BURN)

    canvas.bind("<Configure>", draw)
    return canvas
