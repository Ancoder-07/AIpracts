import tkinter as tk
from tkinter import font as tkfont
import time
import threading
class SmartShopBot:
    def __init__(self, root):
        self.root = root
        self.root.title("ShopBot")
        self.root.geometry("480x680")
        self.root.configure(bg="#F0F2F5")
        self.root.resizable(False, False)
        self.products = {
            "laptop": 50000,
            "phone": 20000,
            "headphones": 2000,
            "watch": 3000,
            "tablet": 15000
        }
        self._build_ui()
        self._show_welcome()
    def _build_ui(self):
        # ── Header bar
        header = tk.Frame(self.root, bg="#075E54", height=64)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        avatar = tk.Label(header, text="S", bg="#128C7E", fg="white",
                          font=("Helvetica", 16, "bold"),
                          width=2, relief="flat")
        avatar.pack(side=tk.LEFT, padx=(16, 10), pady=12)
        info = tk.Frame(header, bg="#075E54")
        info.pack(side=tk.LEFT, pady=10)
        tk.Label(info, text="ShopBot Assistant", bg="#075E54", fg="white",
                 font=("Helvetica", 13, "bold")).pack(anchor="w")
        tk.Label(info, text="Online", bg="#075E54", fg="#90EE90",
                 font=("Helvetica", 9)).pack(anchor="w")
        chat_frame = tk.Frame(self.root, bg="#E5DDD5")
        chat_frame.pack(fill=tk.BOTH, expand=True)
        self.canvas = tk.Canvas(chat_frame, bg="#E5DDD5",
                                highlightthickness=0, bd=0)
        scrollbar = tk.Scrollbar(chat_frame, command=self.canvas.yview,
                                 bg="#E5DDD5", troughcolor="#E5DDD5",
                                 width=6, relief="flat", bd=0)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.msg_frame = tk.Frame(self.canvas, bg="#E5DDD5")
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.msg_frame, anchor="nw"
        )
        self.msg_frame.bind("<Configure>", self._on_frame_resize)
        self.canvas.bind("<Configure>", self._on_canvas_resize)
        # ── Quick-reply chips
        self.chips_frame = tk.Frame(self.root, bg="#F0F2F5", pady=6)
        self.chips_frame.pack(fill=tk.X)
        self._build_chips()
        # ── Input bar
        input_bar = tk.Frame(self.root, bg="#F0F2F5", pady=8)
        input_bar.pack(fill=tk.X, side=tk.BOTTOM)
        input_container = tk.Frame(input_bar, bg="white",
                                   relief="flat", bd=1,
                                   highlightbackground="#CCCCCC",
                                   highlightthickness=1)
        input_container.pack(side=tk.LEFT, fill=tk.X,
                             expand=True, padx=(12, 6))
        self.entry = tk.Entry(input_container, bg="white", fg="#333333",
                              font=("Helvetica", 12), relief="flat",
                              bd=6, insertbackground="#333333")
        self.entry.pack(fill=tk.X)
        self.entry.bind("<Return>", lambda e: self._send())
        self.entry.insert(0, "Type a message...")
        self.entry.config(fg="#AAAAAA")
        self.entry.bind("<FocusIn>",  self._clear_placeholder)
        self.entry.bind("<FocusOut>", self._restore_placeholder)
        send_btn = tk.Button(input_bar, text="➤", bg="#075E54", fg="white",
                             font=("Helvetica", 14), relief="flat",
                             bd=0, padx=12, pady=4, cursor="hand2",
                             activebackground="#128C7E",
                             command=self._send)
        send_btn.pack(side=tk.LEFT, padx=(0, 12))
    def _build_chips(self):
        for w in self.chips_frame.winfo_children():
            w.destroy()
        chips = ["Show products", "Delivery info",
                 "Price of laptop", "Return policy", "Help"]
        for chip in chips:
            btn = tk.Button(
                self.chips_frame, text=chip,
                bg="white", fg="#075E54",
                font=("Helvetica", 9),
                relief="flat", bd=0,
                padx=10, pady=4,
                cursor="hand2",
                activebackground="#DCF8C6",
                highlightbackground="#075E54",
                highlightthickness=1,
                command=lambda c=chip: self._chip_send(c)
            )
            btn.pack(side=tk.LEFT, padx=4)
    def _on_frame_resize(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_resize(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _clear_placeholder(self, event):
        if self.entry.get() == "Type a message...":
            self.entry.delete(0, tk.END)
            self.entry.config(fg="#333333")
    def _restore_placeholder(self, event):
        if self.entry.get() == "":
            self.entry.insert(0, "Type a message...")
            self.entry.config(fg="#AAAAAA")
    def _add_bubble(self, text, is_user):
        wrapper = tk.Frame(self.msg_frame, bg="#E5DDD5", pady=2)
        wrapper.pack(fill=tk.X, padx=10)

        bubble_color = "#DCF8C6" if is_user else "white"
        anchor       = "e"      if is_user else "w"
        side         = tk.RIGHT if is_user else tk.LEFT

        bubble = tk.Frame(wrapper, bg=bubble_color,
                          relief="flat", bd=0,
                          padx=10, pady=6)

        label = tk.Label(bubble, text=text, bg=bubble_color,
                         fg="#333333", font=("Helvetica", 11),
                         wraplength=280, justify=tk.LEFT, anchor="w")
        label.pack()
        now = time.strftime("%H:%M")
        ts  = tk.Label(bubble, text=now, bg=bubble_color,
                       fg="#AAAAAA", font=("Helvetica", 8))
        ts.pack(anchor="e")

        bubble.pack(side=side, anchor=anchor)
        self.root.after(50, self._scroll_bottom)

    def _typing_indicator(self):
        """Show '...' bubble then remove it after delay."""
        wrapper = tk.Frame(self.msg_frame, bg="#E5DDD5", pady=2)
        wrapper.pack(fill=tk.X, padx=10)
        bubble = tk.Frame(wrapper, bg="white", relief="flat",
                          bd=0, padx=12, pady=8)
        lbl = tk.Label(bubble, text="● ● ●", bg="white",
                       fg="#AAAAAA", font=("Helvetica", 10))
        lbl.pack()
        bubble.pack(side=tk.LEFT, anchor="w")
        self.root.after(50, self._scroll_bottom)
        return wrapper
    def _scroll_bottom(self):
        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1.0)
    def _chip_send(self, text):
        self._process_send(text)
    def _send(self):
        msg = self.entry.get().strip()
        if not msg or msg == "Type a message...":
            return
        self.entry.delete(0, tk.END)
        self._process_send(msg)
    def _process_send(self, msg):
        self._add_bubble(msg, is_user=True)
        indicator = self._typing_indicator()
        def respond():
            time.sleep(0.8)
            reply = self._chatbot_logic(msg)
            self.root.after(0, lambda: (
                indicator.destroy(),
                self._add_bubble(reply, is_user=False)
            ))

        threading.Thread(target=respond, daemon=True).start()
    def _chatbot_logic(self, msg):
        msg = msg.lower()
        if any(w in msg for w in ["hi", "hello", "hey"]):
            return "Hello! You can ask me about products, prices, delivery, or orders."
        elif any(w in msg for w in ["product", "items", "list", "show"]):
            return "We have: " + ", ".join(self.products.keys())
        elif any(w in msg for w in ["order", "buy", "purchase"]):
            return "You can order products from our website."
        elif any(w in msg for w in ["delivery", "shipping"]):
            return "Delivery takes 3-5 business days depending on your location."
        elif any(w in msg for w in ["refund", "return"]):
            return "Refunds are available within 7 days of purchase."
        elif "help" in msg:
            return "Try: 'show products', 'price of laptop', 'delivery time'"
        elif any(w in msg for w in ["bye", "exit"]):
            return "Thanks for visiting! Have a great day!"
        else:
            for product, price in self.products.items():
                if product in msg:
                    return f"The price of {product} is Rs.{price:,}"
            return "Sorry, I didn't understand. Try asking about products or prices."

    def _show_welcome(self):
        self._add_bubble(
            "Hi! I'm your ShopBot assistant.\nAsk me about products, prices, delivery, or orders!",
            is_user=False
        )
if __name__ == "__main__":
    root = tk.Tk()
    app = SmartShopBot(root)
    root.mainloop()
