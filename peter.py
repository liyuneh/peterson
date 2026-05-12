# Ultimate Operating System Simulator (Professional GUI Version)

# ============================================================
# ULTIMATE OPERATING SYSTEM SIMULATOR
# ============================================================
# FEATURES
# ------------------------------------------------------------
# 1. Peterson's Solution
#    - Real spinning state
#    - Visible turn variable
#    - Progress bars
#    - Timeline logs
#    - Critical section visualization
#
# 2. Linked List Memory Management
#    - First Fit Allocation
#    - Best Fit Allocation
#    - Worst Fit Allocation
#    - Coalescing
#    - Fragmentation Meter
#    - Statistics Panel
#    - Linked List Visualization
#
# ============================================================

import customtkinter as ctk
from tkinter import ttk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ============================================================
# PETERSON'S SOLUTION
# ============================================================

class PetersonSimulator(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.flag = [False, False]
        self.turn = 0

        self.build_ui()

    def build_ui(self):

        title = ctk.CTkLabel(
            self,
            text="Peterson's Solution Simulator",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=10)

        self.turn_label = ctk.CTkLabel(
            self,
            text="TURN = 0",
            font=("Arial", 18)
        )
        self.turn_label.pack(pady=5)

        self.status = ctk.CTkLabel(
            self,
            text="READY",
            text_color="lightgreen"
        )
        self.status.pack(pady=5)

        # Process 1
        self.p1 = ctk.CTkLabel(
            self,
            text="PROCESS 1 : READY",
            fg_color="gray",
            width=350,
            height=50,
            corner_radius=10
        )
        self.p1.pack(pady=10)

        self.p1_bar = ttk.Progressbar(
            self,
            length=350
        )
        self.p1_bar.pack()

        # Critical Section
        self.cs = ctk.CTkLabel(
            self,
            text="CRITICAL SECTION : FREE",
            fg_color="green",
            width=350,
            height=70,
            corner_radius=10,
            font=("Arial", 18, "bold")
        )
        self.cs.pack(pady=20)

        # Process 2
        self.p2 = ctk.CTkLabel(
            self,
            text="PROCESS 2 : READY",
            fg_color="gray",
            width=350,
            height=50,
            corner_radius=10
        )
        self.p2.pack(pady=10)

        self.p2_bar = ttk.Progressbar(
            self,
            length=350
        )
        self.p2_bar.pack()

        # Buttons
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=20)

        ctk.CTkButton(
            btn_frame,
            text="RUN P1",
            command=lambda: self.start_process(0)
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btn_frame,
            text="RUN P2",
            command=lambda: self.start_process(1)
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btn_frame,
            text="RESET",
            command=self.reset
        ).pack(side="left", padx=10)

        # Logs
        self.logs = ctk.CTkTextbox(
            self,
            width=700,
            height=180
        )
        self.logs.pack(pady=10)

        # Theory explanation
        self.explain = ctk.CTkLabel(
            self,
            text="Mutual Exclusion is guaranteed using flag[] and turn variable."
        )
        self.explain.pack(pady=10)

        # Color legend
        legend = ctk.CTkFrame(self)
        legend.pack(pady=10)

        ctk.CTkLabel(legend, text="🟢 FREE").pack(side="left", padx=10)
        ctk.CTkLabel(legend, text="🔴 RUNNING").pack(side="left", padx=10)
        ctk.CTkLabel(legend, text="🟡 SPINNING").pack(side="left", padx=10)

    def log(self, msg):
        self.logs.insert("end", f"▶ {msg}\n")
        self.logs.see("end")

    def reset(self):

        self.flag = [False, False]
        self.turn = 0

        self.turn_label.configure(text="TURN = 0")
        self.status.configure(
            text="READY",
            text_color="lightgreen"
            )
        self.cs.configure(
            text="CRITICAL SECTION : FREE",
            fg_color="green"
        )

        self.p1.configure(
            text="PROCESS 1 : READY",
            fg_color="gray"
        )

        self.p2.configure(
            text="PROCESS 2 : READY",
            fg_color="gray"
        )

        self.p1_bar['value'] = 0
        self.p2_bar['value'] = 0

        self.logs.delete("1.0", "end")

        self.explain.configure(
        text="Mutual Exclusion is guaranteed using flag[] and turn variable."
            )

    def start_process(self, i):

        if self.flag[i]:

            self.log(f"P{i+1} already active")

            return

        j = 1 - i

        self.flag[i] = True

        self.turn = j

        self.turn_label.configure(
            text=f"TURN = {self.turn}"
        )

        self.log(
            f"P{i+1} SET flag=True, turn={self.turn}"
        )

        self.check(i, j)

    def check(self, i, j):

        if self.flag[j] and self.turn == j:

            self.status.configure(
                text=f"P{i+1} SPINNING"
            )

            self.explain.configure(
                text=f"P{i+1} waits because flag[{j}] = True and turn = {j}"
            )

            if i == 0:
                self.p1.configure(
                    text="PROCESS 1 : SPINNING",
                    fg_color="orange"
                )
            else:
                self.p2.configure(
                    text="PROCESS 2 : SPINNING",
                    fg_color="orange"
                )

            self.after(1000, lambda: self.check(i, j))
            return

        self.enter_cs(i)

    def enter_cs(self, i):

        self.cs.configure(
            text=f"CRITICAL SECTION : P{i+1}",
            fg_color="red"
        )

        self.status.configure(
            text=f"P{i+1} ENTERED CS"
        )

        self.log(f"P{i+1} ENTERED CRITICAL SECTION")

        if i == 0:

            self.p1.configure(
                text="PROCESS 1 : RUNNING",
                fg_color="red"
            )

            self.animate_step(self.p1_bar)

        else:

            self.p2.configure(
                text="PROCESS 2 : RUNNING",
                fg_color="red"
            )

            self.animate_step(self.p2_bar)

        self.after(
            2500,
            lambda: self.leave_cs(i)
        )
    def leave_cs(self, i):

        self.flag[i] = False

        self.cs.configure(
            text="CRITICAL SECTION : FREE",
            fg_color="green"
        )

        self.status.configure(
            text=f"P{i+1} LEFT CS"
        )

        self.log(f"P{i+1} LEFT CRITICAL SECTION")

        if i == 0:
            self.p1.configure(
                text="PROCESS 1 : READY",
                fg_color="gray"
            )
            self.p1_bar['value'] = 0
        else:
            self.p2.configure(
                text="PROCESS 2 : READY",
                fg_color="gray"
            )
            self.p2_bar['value'] = 0
    def animate_step(self, bar, value=0):

        if value > 100:
            return

        bar['value'] = value

        self.after(
            20,
            lambda: self.animate_step(bar, value + 1)
        )

# ============================================================
# MEMORY MANAGEMENT
# ============================================================

class MemoryManager(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.blocks = [(0, 1000, True)]

        self.build_ui()

    def build_ui(self):

        title = ctk.CTkLabel(
            self,
            text="Linked List Memory Management",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=10)

        control = ctk.CTkFrame(self)
        control.pack(pady=10)

        self.entry = ctk.CTkEntry(
            control,
            placeholder_text="Allocation Size"
        )
        self.entry.pack(side="left", padx=10)

        self.free_entry = ctk.CTkEntry(
            control,
            placeholder_text="Free Address"
        )
        self.free_entry.pack(side="left", padx=10)

        self.algorithm = ctk.CTkComboBox(
            control,
            values=["First Fit", "Best Fit", "Worst Fit"]
        )
        self.algorithm.set("First Fit")
        self.algorithm.pack(side="left", padx=10)

        ctk.CTkButton(
            control,
            text="ALLOCATE",
            command=self.allocate
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            control,
            text="FREE",
            command=self.free_block
        ).pack(side="left", padx=10)
        
        ctk.CTkButton(
            control,
            text="RESET MEMORY",
            command=self.reset_memory
        ).pack(side="left", padx=10)

        self.canvas = ctk.CTkCanvas(
            self,
            width=950,
            height=260,
            bg="#1e1e1e",
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

        self.fragment_label = ctk.CTkLabel(
            self,
            text="Fragmentation: 0%"
        )
        self.fragment_label.pack()

        self.stats = ctk.CTkTextbox(
            self,
            width=350,
            height=120
        )
        self.stats.pack(pady=10)

        self.logs = ctk.CTkTextbox(
            self,
            width=700,
            height=150
        )
        self.logs.pack(pady=10)

        self.draw()

    def log(self, msg):
        self.logs.insert("end", f"▶ {msg}\n")
        self.logs.see("end")
    
    def reset_memory(self):

        self.blocks = [(0, 1000, True)]

        self.logs.delete("1.0", "end")

        self.draw()

        self.log("Memory Reset Complete")

    def allocate(self):

        try:
            size = int(self.entry.get())
        except:
            self.log("Invalid allocation size")
            return

        holes = [b for b in self.blocks if b[2] and b[1] >= size]

        if not holes:
            self.log("Allocation Failed")
            return

        method = self.algorithm.get()
        if size <= 0:

            self.log("Allocation size must be positive      ")

            return
        if size > 1000:

            self.log("Allocation exceeds total memory")

            return
        if method == "First Fit":
            chosen = holes[0]

        elif method == "Best Fit":
            chosen = min(holes, key=lambda x: x[1])

        else:
            chosen = max(holes, key=lambda x: x[1])

        start, s, free = chosen

        new_blocks = []
        allocated = False

        for b in self.blocks:

            if b == chosen and not allocated:

                new_blocks.append((start, size, False))

                if s > size:
                    new_blocks.append((start + size, s - size, True))

                allocated = True

            else:
                new_blocks.append(b)

        self.blocks = new_blocks

        self.log(f"Allocated {size}KB using {method}")

        self.entry.delete(0, "end")

        self.draw()

    def free_block(self):

        try:
            address = int(self.free_entry.get())
        except:
            self.log("Invalid address")
            return

        found = False

        for i in range(len(self.blocks)):

            start, size, free = self.blocks[i]

            if start == address and not free:

                self.blocks[i] = (start, size, True)
                found = True
                self.log(f"Freed block at address {address}")
                break

        if not found:
            self.log("Block not found")

        self.coalesce()

        self.free_entry.delete(0, "end")

        self.draw()

    def coalesce(self):

        new_blocks = []

        for b in self.blocks:

            if new_blocks and new_blocks[-1][2] and b[2]:

                s1, sz1, _ = new_blocks[-1]

                new_blocks[-1] = (
                    s1,
                    sz1 + b[1],
                    True
                )

            else:
                new_blocks.append(b)

        self.blocks = new_blocks

    def draw(self):

        self.canvas.delete("all")

        x = 20

        used = 0
        free_mem = 0
        holes = 0

        for i, (start, size, free) in enumerate(self.blocks):

            color = "green" if free else "red"
            label = "H" if free else "P"

            width = max(size * 0.5, 60)

            self.canvas.create_rectangle(
                x,
                80,
                x + width,
                170,
                fill=color,
                outline="white",
                width=3
            )

            self.canvas.create_text(
                x + width/2,
                55,
                fill="white",
                text=f"{label} {size}KB\n{start}-{start+size-1}",
                font=("Arial", 10, "bold")
            )

            if i != len(self.blocks)-1:
                self.canvas.create_text(
                    x + width + 15,
                    125,
                    fill="white",
                    text="→",
                    font=("Arial", 22, "bold")
                )

            x += width + 40

            if free:
                free_mem += size
                holes += 1
            else:
                used += size

        if free_mem > 0:
            largest_free = max(
            [b[1] for b in self.blocks if b[2]],
            default=0
            )

            fragmentation = (
            1 - (largest_free / free_mem)
             ) * 100

        else:
            fragmentation = 0

        self.fragment_label.configure(
            text=f"Fragmentation: {fragmentation:.2f}%"
        )

        self.stats.delete("1.0", "end")

        self.stats.insert(
            "end",
            f"Total Memory: 1000KB\n"
            f"Used Memory: {used}KB\n"
            f"Free Memory: {free_mem}KB\n"
            f"Holes: {holes}\n"
            f"Blocks: {len(self.blocks)}"
        )

# ============================================================
# MAIN APPLICATION
# ============================================================

class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Ultimate Operating System Simulator")

        self.geometry("1400x900")

        # fullscreen optional
        self.bind(
            '<Escape>',
            lambda e: self.attributes('-fullscreen', False)
        )

        notebook = ctk.CTkTabview(self)
        notebook.pack(fill="both", expand=True, padx=20, pady=20)

        notebook.add("Peterson")
        notebook.add("Memory")

        peterson = PetersonSimulator(
            notebook.tab("Peterson")
        )
        peterson.pack(fill="both", expand=True)

        memory = MemoryManager(
            notebook.tab("Memory")
        )
        memory.pack(fill="both", expand=True)

# ============================================================
# RUN PROGRAM
# ============================================================

if __name__ == "__main__":

    app = App()

    app.mainloop()



