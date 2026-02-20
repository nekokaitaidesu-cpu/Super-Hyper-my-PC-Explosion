import tkinter as tk


class FakeBSOD:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("")
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True)
        self.root.configure(bg="black")
        self.root.bind("<Escape>", lambda e: self.root.destroy())
        # フェーズ1: 透明風 + 待機カーソル
        self.root.configure(bg="black")
        self.root.attributes("-alpha", 0.01)
        self.root.config(cursor="watch")
        self.root.after(10000, self.phase_blackout)

    def phase_blackout(self):
        """フェーズ2: 暗転"""
        self.root.attributes("-alpha", 1.0)
        self.root.configure(bg="black")
        self.root.config(cursor="none")
        self.root.after(2500, self.phase_bsod)

    def phase_bsod(self):
        """フェーズ3: 旧式ブルースクリーン"""
        bsod_blue = "#000080"
        font_name = "Consolas"
        self.root.configure(bg=bsod_blue)

        # 旧式BSODテキスト
        bsod_text = (
            "A problem has been detected and Windows has been shut down to prevent\n"
            "damage to your computer.\n"
            "\n"
            "IRQL_NOT_LESS_OR_EQUAL\n"
            "\n"
            "If this is the first time you've seen this Stop error screen,\n"
            "restart your computer. If this screen appears again, follow\n"
            "these steps:\n"
            "\n"
            "Check to make sure any new hardware or software is properly installed.\n"
            "If this is a new installation, ask your hardware or software manufacturer\n"
            "for any Windows updates you might need.\n"
            "\n"
            "If problems continue, disable or remove any newly installed hardware\n"
            "or software. Disable BIOS memory options such as caching or shadowing.\n"
            "If you need to use Safe Mode to remove or disable components, restart\n"
            "your computer, press F8 to select Advanced Startup Options, and then\n"
            "select Safe Mode.\n"
            "\n"
            "Technical information:\n"
            "\n"
            "*** STOP: 0x0000000A (0x00000028, 0x00000002, 0x00000001, 0x804E3B12)\n"
            "\n"
            "\n"
            "Beginning dump of physical memory...\n"
            "Physical memory dump complete.\n"
            "Contact your system administrator or technical support group for\n"
            "further assistance."
        )

        error_msg = tk.Label(
            self.root,
            text=bsod_text,
            font=(font_name, 15),
            fg="white",
            bg=bsod_blue,
            justify="left",
            anchor="nw",
        )
        error_msg.place(x=60, y=60)

        # ネタばらしメッセージ（画面下部）
        reveal = tk.Label(
            self.root,
            text="To iu bluescreen ppoi fake app dayo. "
            "ESC key de kaijo dekiruyo.\n"
            "Odorokasete gomen ne. "
            "(45sec de katteni kono app ha syuryou shimasu.)",
            font=(font_name, 13),
            fg="#AAAAAA",
            bg=bsod_blue,
            justify="left",
        )
        reveal.place(x=60, rely=0.85)

        # 45秒後に自動終了
        self.root.after(45000, self.root.destroy)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = FakeBSOD()
    app.run()
