import tkinter as tk
import random
import math

# --------- CONFIG ---------
BG = "#ffe6f2"          # pastel pink
KITTY_OUTLINE = "#ff99c8"
KITTY_FILL = "#fff7fb"
BOW = "#ff5fa2"
HEART = "#ff7aa2"
TEXT = "#b4005a"
BTN_BG = "#ffc7de"
BTN_FG = "#7a0040"
QUESTION = "Đố Thỏ bít Tít thúi có hào hứng đến ngày kỉ niệm không?"
CELEB_TEXT = "Ở bên anh là lẽ phải, happy anni 30/08"
# --------------------------

class KittyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hello Kitty — Happy Anni 💗")
        self.root.resizable(False, False)
        self.canvas = tk.Canvas(root, width=720, height=520, bg=BG, highlightthickness=0)
        self.canvas.pack()

        # UI: question text
        self.q = self.canvas.create_text(
            360, 48, text=QUESTION, font=("Comic Sans MS", 16, "bold"), fill=TEXT
        )

        # main group anchor
        self.anchor_x, self.anchor_y = 360, 270  # kitty center
        self.group_ids = []  # all kitty parts for transforms
        self.hearts = []     # active falling hearts
        self.animating = False

        # draw kitty + buttons
        self.draw_kitty()
        self.draw_buttons()

    # ---------- Drawing ----------
    def draw_kitty(self):
        # head
        r = 95
        head = self.canvas.create_oval(self.anchor_x - r, self.anchor_y - r,
                                       self.anchor_x + r, self.anchor_y + r,
                                       fill=KITTY_FILL, outline=KITTY_OUTLINE, width=4)
        # ears (triangles)
        ear1 = self.polygon([(self.anchor_x - 65, self.anchor_y - 80),
                             (self.anchor_x - 110, self.anchor_y - 150),
                             (self.anchor_x - 25, self.anchor_y - 125)], fill=KITTY_FILL)
        ear2 = self.polygon([(self.anchor_x + 65, self.anchor_y - 80),
                             (self.anchor_x + 25, self.anchor_y - 125),
                             (self.anchor_x + 110, self.anchor_y - 150)], fill=KITTY_FILL)
        for e in (ear1, ear2):
            self.canvas.itemconfig(e, outline=KITTY_OUTLINE, width=4)

        # bow (left ear)
        bow_l = self.canvas.create_oval(self.anchor_x - 100, self.anchor_y - 135,
                                        self.anchor_x - 70,  self.anchor_y - 105,
                                        fill=BOW, outline=KITTY_OUTLINE, width=3)
        bow_r = self.canvas.create_oval(self.anchor_x - 70, self.anchor_y - 135,
                                        self.anchor_x - 40, self.anchor_y - 105,
                                        fill=BOW, outline=KITTY_OUTLINE, width=3)
        bow_c = self.canvas.create_oval(self.anchor_x - 75, self.anchor_y - 122,
                                        self.anchor_x - 60, self.anchor_y - 110,
                                        fill="#ffecf4", outline=KITTY_OUTLINE, width=2)

        # eyes + nose
        eye_l = self.canvas.create_oval(self.anchor_x - 38, self.anchor_y - 10,
                                        self.anchor_x - 20, self.anchor_y + 8,
                                        fill="#2b2b2b", outline="")
        eye_r = self.canvas.create_oval(self.anchor_x + 20, self.anchor_y - 10,
                                        self.anchor_x + 38, self.anchor_y + 8,
                                        fill="#2b2b2b", outline="")
        nose = self.canvas.create_oval(self.anchor_x - 8, self.anchor_y + 10,
                                       self.anchor_x + 8, self.anchor_y + 24,
                                       fill="#f5b700", outline="")
        # whiskers (3 each side)
        whiskers = []
        for dy in (-12, 0, 12):
            whiskers.append(self.canvas.create_line(self.anchor_x - 20, self.anchor_y + dy,
                                                    self.anchor_x - 90, self.anchor_y + dy - 6,
                                                    fill="#2b2b2b", width=3, capstyle="round"))
            whiskers.append(self.canvas.create_line(self.anchor_x + 20, self.anchor_y + dy,
                                                    self.anchor_x + 90, self.anchor_y + dy - 6,
                                                    fill="#2b2b2b", width=3, capstyle="round"))

        # body (oval)
        body = self.canvas.create_oval(self.anchor_x - 55, self.anchor_y + 65,
                                       self.anchor_x + 55, self.anchor_y + 155,
                                       fill=KITTY_FILL, outline=KITTY_OUTLINE, width=4)

        # arms up
        # left arm (label "Không")
        self.left_hand_center = (self.anchor_x - 110, self.anchor_y + 25)
        arm_l = self.canvas.create_oval(self.left_hand_center[0] - 24, self.left_hand_center[1] - 24,
                                        self.left_hand_center[0] + 24, self.left_hand_center[1] + 24,
                                        fill=KITTY_FILL, outline=KITTY_OUTLINE, width=4)
        # right arm (label "Có")
        self.right_hand_center = (self.anchor_x + 110, self.anchor_y + 25)
        arm_r = self.canvas.create_oval(self.right_hand_center[0] - 24, self.right_hand_center[1] - 24,
                                        self.right_hand_center[0] + 24, self.right_hand_center[1] + 24,
                                        fill=KITTY_FILL, outline=KITTY_OUTLINE, width=4)

        # store group ids
        self.group_ids = [head, ear1, ear2, bow_l, bow_r, bow_c, eye_l, eye_r, nose, *whiskers, body, arm_l, arm_r]

        # cute caption
        self.caption = self.canvas.create_text(
            360, 90, text="Hello Kitty giơ tay chào nè 🐱🎀", font=("Comic Sans MS", 13), fill=TEXT
        )

    def polygon(self, pts, **kw):
        flat = []
        for x, y in pts:
            flat.extend([x, y])
        return self.canvas.create_polygon(*flat, **kw, smooth=True, splinesteps=20)

    def draw_buttons(self):
        # invisible button areas near hands, plus visible pastel tags
        # Left: "Không"
        self.btn_no = tk.Button(self.root, text="Không", font=("Comic Sans MS", 13, "bold"),
                                bg=BTN_BG, fg=BTN_FG, activebackground=BTN_BG, activeforeground=BTN_FG,
                                bd=0, relief="flat", cursor="hand2", command=self.on_no)
        self.btn_yes = tk.Button(self.root, text="Có", font=("Comic Sans MS", 13, "bold"),
                                 bg=BTN_BG, fg=BTN_FG, activebackground=BTN_BG, activeforeground=BTN_FG,
                                 bd=0, relief="flat", cursor="hand2", command=self.on_yes)

        # place near hands
        self.btn_no.place(x=self.left_hand_center[0]-30, y=self.left_hand_center[1]-56, width=70, height=36)
        self.btn_yes.place(x=self.right_hand_center[0]-20, y=self.right_hand_center[1]-56, width=60, height=36)

    # ---------- Interactions ----------
    def on_no(self):
        if self.animating:
            return
        self.say("Sai rồi 🤭", duration=1500)
        self.animating = True
        self.wave_hand(left=True, times=3)
        self.shake_head(times=8, amplitude=8, speed=28)
        # cho ny đọc xong, reset sau 3 giây
        self.root.after(3000, self.reset_scene_after)

    def on_yes(self):
        if self.animating:
            return
        self.animating = True
        self.spawn_hearts(n=35)
        self.say("Ở bên anh là lẽ phải 💘", duration=1800)
        # sau 2 giây mới hiện câu full
        self.root.after(2000, lambda: self.say(CELEB_TEXT, duration=2200))
        # giữ khoảng 5 giây cho ny đọc, rồi reset
        self.root.after(5000, self.reset_scene_after)

    # ---------- Effects ----------
    def say(self, text, duration=1200):
        # speech bubble-like banner
        if hasattr(self, "bubble"):
            self.canvas.delete(self.bubble)
            self.canvas.delete(self.bubble_text)
        x1, y1, x2, y2 = 110, 410, 610, 470
        self.bubble = self.canvas.create_rounded_rect = self.round_rect(x1, y1, x2, y2, r=20,
                                                                         fill="#ffe9f3",
                                                                         outline="#ffb3cf",
                                                                         width=2)
        self.bubble_text = self.canvas.create_text((x1+x2)//2, (y1+y2)//2,
                                                   text=text, font=("Comic Sans MS", 14, "bold"),
                                                   fill=TEXT)
        self.root.after(duration, self.clear_bubble)

    def clear_bubble(self):
        if hasattr(self, "bubble"):
            self.canvas.delete(self.bubble)
            self.canvas.delete(self.bubble_text)
            delattr(self, "bubble")
            delattr(self, "bubble_text")

    def round_rect(self, x1, y1, x2, y2, r=20, **kw):
        # draw a rounded rectangle using 4 arcs + 4 lines
        items = []
        items.append(self.canvas.create_arc(x1, y1, x1+2*r, y1+2*r, start=90, extent=90, style="pieslice", **kw))
        items.append(self.canvas.create_arc(x2-2*r, y1, x2, y1+2*r, start=0, extent=90, style="pieslice", **kw))
        items.append(self.canvas.create_arc(x2-2*r, y2-2*r, x2, y2, start=270, extent=90, style="pieslice", **kw))
        items.append(self.canvas.create_arc(x1, y2-2*r, x1+2*r, y2, start=180, extent=90, style="pieslice", **kw))
        items.append(self.canvas.create_rectangle(x1+r, y1, x2-r, y2, **kw))
        items.append(self.canvas.create_rectangle(x1, y1+r, x2, y2-r, **kw))
        # group them via a single tag and return the first id to delete later is enough
        # (we also return the middle rectangle id as the "bubble" id)
        return items[-1]

    def wave_hand(self, left=True, times=3):
        # small rotation around shoulder by moving the hand oval up/down
        cx, cy = (self.left_hand_center if left else self.right_hand_center)
        hand_id = self.nearest_oval_at(cx, cy)
        if not hand_id:
            return

        seq = [(-10, -6), (0, 0), (10, 6), (0, 0)] * times
        def step(i=0):
            if i >= len(seq):
                return
            dx, dy = seq[i]
            self.canvas.move(hand_id, dx, dy)
            self.root.after(50, lambda: step(i+1))
        step()

    def nearest_oval_at(self, x, y):
        ids = self.canvas.find_overlapping(x-25, y-25, x+25, y+25)
        # choose an oval that belongs to kitty
        for i in ids:
            if i in self.group_ids:
                return i
        return ids[0] if ids else None

    def shake_head(self, times=8, amplitude=8, speed=25, on_done=None):
        # move all kitty parts left-right around anchor (horizontal oscillation)
        def dir_of(k): return -1 if k % 2 == 0 else 1
        def step(k=0):
            if k >= times:
                if on_done:
                    on_done()
                return
            dx = dir_of(k) * amplitude
            for gid in self.group_ids:
                self.canvas.move(gid, dx, 0)
            self.root.after(speed, lambda: step(k+1))
        step()

    def spawn_hearts(self, n=30):
        # create heart shapes at random x, spawn above top area, let them fall
        for _ in range(n):
            x = random.randint(40, 680)
            y = random.randint(-260, -30)
            s = random.randint(10, 20)
            h = self.draw_heart(x, y, s)
            self.hearts.append((h, random.uniform(1.5, 3.4), random.uniform(-0.7, 0.7)))
        self.fall_hearts()

    def draw_heart(self, x, y, size):
        # heart with two circles + triangle polygon
        r = size
        c1 = self.canvas.create_oval(x - r, y - r, x, y, fill=HEART, outline="")
        c2 = self.canvas.create_oval(x, y - r, x + r, y, fill=HEART, outline="")
        tri = self.canvas.create_polygon(x - r - 1, y - 2,
                                         x + r + 1, y - 2,
                                         x, y + int(1.5*r),
                                         fill=HEART, outline="")
        return (c1, c2, tri)

    def move_heart(self, heart, dx, dy):
        for part in heart:
            self.canvas.move(part, dx, dy)

    def fall_hearts(self):
        if not self.hearts:
            return
        alive = []
        for (heart, vy, sway) in self.hearts:
            # gentle sway with sine on current y
            # get any part's bbox to read y
            part = heart[0]
            bbox = self.canvas.bbox(part)
            _, y1, _, _ = bbox
            dx = sway * math.sin(y1 / 15.0)
            self.move_heart(heart, dx, vy)
            # keep if not below bottom
            if y1 < 540:
                alive.append((heart, vy, sway))
            else:
                # delete all parts
                for p in heart:
                    self.canvas.delete(p)
        self.hearts = alive
        self.root.after(16, self.fall_hearts)

    def reset_scene_after(self):
        # wait a tick to avoid jitter if called from animation
        self.root.after(200, self.reset_scene)

    def reset_scene(self):
        # clear hearts + bubble, reset kitty to original center by computing its avg offset
        self.clear_bubble()
        # remove any remaining hearts
        for heart, _, _ in self.hearts:
            for p in heart:
                self.canvas.delete(p)
        self.hearts.clear()
        # compute kitty current centroid offset using head bbox
        head = self.group_ids[0]
        hx1, hy1, hx2, hy2 = self.canvas.bbox(head)
        cur_cx, cur_cy = (hx1+hx2)//2, (hy1+hy2)//2
        dx, dy = self.anchor_x - cur_cx, self.anchor_y - cur_cy
        if dx or dy:
            for gid in self.group_ids:
                self.canvas.move(gid, dx, dy)
        self.animating = False

# --- run ---
if __name__ == "__main__":
    root = tk.Tk()
    app = KittyApp(root)
    root.mainloop()
