"""Sokoban tối giản - đẩy hộp vào ô đích (Tkinter).

Chạy chương trình:  python main.py
"""
import tkinter as tk

O = 56
NEN = "#22223b"

BAN_DO = """
#########
#  #    #
# $#  . #
#@ $  . #
#  #    #
#########
"""

PHIM = {
    "up": (0, -1), "w": (0, -1),
    "down": (0, 1), "s": (0, 1),
    "left": (-1, 0), "a": (-1, 0),
    "right": (1, 0), "d": (1, 0),
}

HUONG_DAN = (
    "CÁCH CHƠI\n\n"
    "• Đẩy hết hộp vào chấm đỏ.\n"
    "• Mũi tên / WASD: đi\n"
    "• Esc: về menu"
)

# --- 1. Đọc bản đồ ---
cac_dong = BAN_DO.strip("\n").split("\n")
rong, cao = len(cac_dong[0]), len(cac_dong)
TUONG, DICH, hop_goc = set(), set(), set()
nguoi_goc = (0, 0)

for y, dong in enumerate(cac_dong):
    for x, kt in enumerate(dong):
        if kt == "#":   TUONG.add((x, y))
        elif kt == ".": DICH.add((x, y))
        elif kt == "$": hop_goc.add((x, y))
        elif kt == "@": nguoi_goc = (x, y)

game = {"nguoi": nguoi_goc, "hop": set(hop_goc), "buoc": 0, "thang": False, "o_menu": True}


# --- 2. Vẽ màn hình (tách nền tĩnh và vật động) ---
def o_vuong(x, y, le=0):
    return x * O + le, y * O + le, (x + 1) * O - le, (y + 1) * O - le


def ve_nen():
    """Vẽ 1 lần lúc vào màn: tường, sàn và chấm đích."""
    canvas.delete("all")
    for y in range(cao):
        for x in range(rong):
            mau = "#6c757d" if (x, y) in TUONG else "#e9ecef"
            canvas.create_rectangle(o_vuong(x, y), fill=mau, outline="#dee2e6")
    for x, y in DICH:
        canvas.create_oval(o_vuong(x, y, 20), fill="#e63946", outline="")


def ve_dong():
    """Chỉ xóa và vẽ lại vật di chuyển (gắn nhãn tags='dong')."""
    canvas.delete("dong")

    for x, y in game["hop"]:
        mau = "#74c365" if (x, y) in DICH else "#c98a4b"
        canvas.create_rectangle(o_vuong(x, y, 6), fill=mau, outline="#6e4219", tags="dong")

    x, y = game["nguoi"]
    canvas.create_oval(o_vuong(x, y, 8), fill="#3a86ff", outline="#1b3f94", tags="dong")

    da_dat = len(game["hop"] & DICH)
    if game["thang"]:
        nhan.config(text=f"HOÀN THÀNH trong {game['buoc']} bước!")
        gx, gy = rong * O / 2, cao * O / 2
        canvas.create_rectangle(gx - 120, gy - 50, gx + 120, gy + 50, fill="#1d3557", tags="dong")
        canvas.create_text(gx, gy - 18, text="HOÀN THÀNH!", fill="white", font=("Arial", 16, "bold"), tags="dong")
        canvas.create_window(gx, gy + 20, window=nut_ve_menu, tags="dong")
    else:
        nhan.config(text=f"Bước: {game['buoc']}   Hộp: {da_dat}/{len(DICH)}")


# --- 3. Luật chơi & Điều khiển ---
def di_chuyen(dx, dy):
    if game["thang"]:
        return
    x, y = game["nguoi"]
    o_moi = (x + dx, y + dy)

    if o_moi in TUONG:
        return
    if o_moi in game["hop"]:
        o_sau = (o_moi[0] + dx, o_moi[1] + dy)
        if o_sau in TUONG or o_sau in game["hop"]:
            return
        game["hop"].remove(o_moi)
        game["hop"].add(o_sau)

    game["nguoi"] = o_moi
    game["buoc"] += 1
    if game["hop"] == DICH:
        game["thang"] = True
    ve_dong()


def hien_menu():
    game["o_menu"] = True
    khung_menu.tkraise()


def bat_dau():
    game["nguoi"] = nguoi_goc
    game["hop"] = set(hop_goc)
    game["buoc"] = 0
    game["thang"] = False
    game["o_menu"] = False
    ve_nen()
    ve_dong()
    khung_game.tkraise()


def nhan_phim(event):
    phim = event.keysym.lower()
    if game["o_menu"]:
        if phim in ("return", "kp_enter"):
            bat_dau()
    elif phim == "escape":
        hien_menu()
    elif phim in PHIM:
        dx, dy = PHIM[phim]
        di_chuyen(dx, dy)


# --- 4. Giao diện tối giản ---
cua_so = tk.Tk()
cua_so.title("Sokoban")
cua_so.resizable(False, False)

khung_game = tk.Frame(cua_so, bg=NEN)
khung_game.grid(row=0, column=0, sticky="nsew")

nhan = tk.Label(khung_game, bg=NEN, fg="#ffd166", font=("Arial", 13, "bold"))
nhan.pack(pady=8)

canvas = tk.Canvas(khung_game, width=rong * O, height=cao * O)
canvas.pack(side="left", padx=10, pady=10)

tk.Label(khung_game, text=HUONG_DAN, bg=NEN, fg="white", font=("Arial", 10)).pack(side="right", padx=10)
nut_ve_menu = tk.Button(canvas, text="Về menu", command=hien_menu)

# Tạo sau nên khung_menu tự nằm đè lên trên khung_game lúc mở app
khung_menu = tk.Frame(cua_so, bg=NEN)
khung_menu.grid(row=0, column=0, sticky="nsew")

giua = tk.Frame(khung_menu, bg=NEN)
giua.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(giua, text="SOKOBAN", bg=NEN, fg="#ffd166", font=("Arial", 36, "bold")).pack(pady=10)
tk.Button(giua, text="Bắt đầu", width=18, command=bat_dau).pack(pady=5)
tk.Button(giua, text="Thoát", width=18, command=cua_so.destroy).pack(pady=5)

cua_so.bind("<Key>", nhan_phim)
cua_so.mainloop()
