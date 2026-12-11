
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os

# ==========================================
# PROJECT 9: STAGE BACKDROP DEPTH GRID
# ==========================================

class StageBackdropDepthGrid:

    def __init__(self, root):
        self.root = root
        self.root.title("Stage Backdrop Depth Grid")
        self.root.geometry("1250x800")
        self.root.minsize(1050, 700)
        self.root.configure(bg="#101827")

        self.data_file = "backdrop_layout.json"
        self.backdrops = []
        self.selected_id = None
        self.next_id = 1
        self.dragging = False
        self.drag_offset = (0, 0)

        self.cols = 12
        self.rows = 8
        self.cell_w = 60
        self.cell_h = 50

        self.colors = [
            "#16a6c9",
            "#27ae99",
            "#8e7cc3",
            "#e39b42",
            "#d65d75",
            "#5385c5"
        ]

        self.create_interface()
        self.draw_stage()

    # ======================================
    # USER INTERFACE
    # ======================================

    def create_interface(self):

        header = tk.Frame(self.root, bg="#101827")
        header.pack(fill="x", padx=20, pady=15)

        tk.Label(
            header,
            text="STAGE BACKDROP DEPTH GRID",
            font=("Arial", 23, "bold"),
            fg="#eaf6ff",
            bg="#101827"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Arrange backdrop panels and visualize theatre stage depth",
            font=("Arial", 11),
            fg="#8bb8d9",
            bg="#101827"
        ).pack(anchor="w", pady=5)

        self.create_statistics()

        main = tk.Frame(self.root, bg="#101827")
        main.pack(fill="both", expand=True, padx=18, pady=10)

        self.create_controls(main)
        self.create_stage(main)

        footer = tk.Frame(self.root, bg="#101827")
        footer.pack(fill="x", padx=20, pady=10)

        tk.Button(
            footer,
            text="SAVE LAYOUT",
            command=self.save_layout,
            bg="#20b99a",
            fg="white",
            font=("Arial", 10, "bold"),
            width=16
        ).pack(side="left", padx=5)

        tk.Button(
            footer,
            text="LOAD LAYOUT",
            command=self.load_layout,
            bg="#2486c5",
            fg="white",
            font=("Arial", 10, "bold"),
            width=16
        ).pack(side="left", padx=5)

        tk.Button(
            footer,
            text="CLEAR STAGE",
            command=self.clear_stage,
            bg="#c75c68",
            fg="white",
            font=("Arial", 10, "bold"),
            width=16
        ).pack(side="left", padx=5)

        tk.Button(
            footer,
            text="RESET",
            command=self.reset_stage,
            bg="#64748b",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12
        ).pack(side="left", padx=5)

        self.status = tk.Label(
            footer,
            text="Status: Ready",
            bg="#101827",
            fg="#5de0bd",
            font=("Arial", 10, "bold")
        )
        self.status.pack(side="right")

    # ======================================
    # STATISTICS
    # ======================================

    def create_statistics(self):

        panel = tk.Frame(self.root, bg="#101827")
        panel.pack(fill="x", padx=15, pady=5)

        self.stat_labels = {}

        statistics = [
            ("TOTAL BACKDROPS", "total"),
            ("DEPTH LEVELS", "depth"),
            ("FRONT PANELS", "front"),
            ("REAR PANELS", "rear")
        ]

        for title, key in statistics:

            card = tk.Frame(
                panel,
                bg="#173d79",
                padx=20,
                pady=12
            )
            card.pack(side="left", fill="x", expand=True, padx=4)

            tk.Label(
                card,
                text=title,
                bg="#173d79",
                fg="#c6ddff",
                font=("Arial", 9, "bold")
            ).pack()

            value = tk.Label(
                card,
                text="0",
                bg="#173d79",
                fg="white",
                font=("Arial", 20, "bold")
            )
            value.pack()

            self.stat_labels[key] = value

    # ======================================
    # LEFT CONTROL PANEL
    # ======================================

    def create_controls(self, parent):

        panel = tk.Frame(parent, bg="#173052", width=300)
        panel.pack(side="left", fill="y", padx=(0, 12))
        panel.pack_propagate(False)

        tk.Label(
            panel,
            text="BACKDROP CONTROLS",
            bg="#173052",
            fg="white",
            font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=15, pady=15)

        self.entries = {}

        fields = [
            ("Backdrop Name", "name"),
            ("X Position (0-11)", "x"),
            ("Y Position (0-7)", "y"),
            ("Width (grid units)", "width"),
            ("Height (grid units)", "height"),
            ("Depth Level (1-10)", "depth")
        ]

        for label, key in fields:

            tk.Label(
                panel,
                text=label,
                bg="#173052",
                fg="#c6ddff",
                font=("Arial", 10)
            ).pack(anchor="w", padx=15, pady=(7, 2))

            entry = tk.Entry(
                panel,
                font=("Arial", 11),
                bg="#edf5ff",
                fg="#14243c"
            )
            entry.pack(fill="x", padx=15, ipady=5)

            self.entries[key] = entry

        buttons = [
            ("ADD BACKDROP", self.add_backdrop, "#16a6c9"),
            ("UPDATE SELECTED", self.update_backdrop, "#258bc3"),
            ("REMOVE SELECTED", self.remove_backdrop, "#d65d75"),
            ("CLEAR INPUTS", self.clear_inputs, "#64748b")
        ]

        for label, command, color in buttons:

            tk.Button(
                panel,
                text=label,
                command=command,
                bg=color,
                fg="white",
                font=("Arial", 9, "bold"),
                relief="flat"
            ).pack(fill="x", padx=15, pady=6, ipady=7)

        tk.Label(
            panel,
            text="BACKDROP INVENTORY",
            bg="#173052",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", padx=15, pady=(15, 5))

        self.inventory = tk.Listbox(
            panel,
            bg="#102744",
            fg="white",
            font=("Arial", 9),
            selectbackground="#168bd1",
            height=9
        )
        self.inventory.pack(fill="both", expand=True, padx=12, pady=5)

        self.inventory.bind(
            "<<ListboxSelect>>",
            self.select_from_inventory
        )

    # ======================================
    # STAGE CANVAS
    # ======================================

    def create_stage(self, parent):

        frame = tk.Frame(parent, bg="#173052")
        frame.pack(side="left", fill="both", expand=True)

        tk.Label(
            frame,
            text="STAGE CANVAS",
            bg="#173052",
            fg="white",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=15, pady=12)

        self.canvas = tk.Canvas(
            frame,
            width=760,
            height=470,
            bg="#102b59",
            highlightthickness=2,
            highlightbackground="#20c6e8"
        )
        self.canvas.pack(padx=12, pady=5)

        tk.Label(
            frame,
            text="BACK OF STAGE  ↑     |     AUDIENCE / FRONT OF STAGE  ↓",
            bg="#173052",
            fg="#91c8ef",
            font=("Arial", 10, "bold")
        ).pack(pady=8)

        tk.Label(
            frame,
            text="Click a backdrop to select it. Drag it to reposition.",
            bg="#173052",
            fg="#c6ddff",
            font=("Arial", 9)
        ).pack()

        self.canvas.bind("<Button-1>", self.start_drag)
        self.canvas.bind("<B1-Motion>", self.drag_backdrop)
        self.canvas.bind("<ButtonRelease-1>", self.stop_drag)

    # ======================================
    # DRAW STAGE
    # ======================================

    def draw_stage(self):

        self.canvas.delete("all")

        width = self.cols * self.cell_w
        height = self.rows * self.cell_h

        self.canvas.create_text(
            width / 2,
            15,
            text="BACK OF STAGE",
            fill="#eaf6ff",
            font=("Arial", 10, "bold")
        )

        for col in range(self.cols + 1):

            x = col * self.cell_w

            self.canvas.create_line(
                x, 35, x, height + 35,
                fill="#315a8a"
            )

            if col < self.cols:
                self.canvas.create_text(
                    x + self.cell_w / 2,
                    27,
                    text=str(col),
                    fill="white"
                )

        for row in range(self.rows + 1):

            y = row * self.cell_h + 35

            self.canvas.create_line(
                0, y, width, y,
                fill="#315a8a"
            )

            if row < self.rows:
                self.canvas.create_text(
                    10,
                    y + self.cell_h / 2,
                    text=chr(65 + row),
                    fill="white"
                )

        self.canvas.create_text(
            width / 2,
            height + 52,
            text="AUDIENCE / FRONT OF STAGE",
            fill="#eaf6ff",
            font=("Arial", 10, "bold")
        )

        # Draw backdrops in depth order.
        # Higher depth values are shown closer to the audience.

        for item in sorted(
            self.backdrops,
            key=lambda b: b["depth"]
        ):
            self.draw_backdrop(item)

    def draw_backdrop(self, item):

        x = item["x"] * self.cell_w
        y = item["y"] * self.cell_h + 35

        x2 = x + item["width"] * self.cell_w
        y2 = y + item["height"] * self.cell_h

        color = self.colors[(item["depth"] - 1) % len(self.colors)]

        outline = (
            "#ffffff"
            if item["id"] == self.selected_id
            else "#a8dfff"
        )

        self.canvas.create_rectangle(
            x, y, x2, y2,
            fill=color,
            outline=outline,
            width=3,
            tags=("backdrop", f"item_{item['id']}")
        )

        self.canvas.create_text(
            (x + x2) / 2,
            (y + y2) / 2,
            text=f"{item['name']}\nDepth: {item['depth']}",
            fill="white",
            font=("Arial", 9, "bold"),
            tags=("backdrop", f"item_{item['id']}")
        )

    # ======================================
    # INPUT VALIDATION
    # ======================================

    def get_input(self):

        name = self.entries["name"].get().strip()

        if not name:
            raise ValueError("Backdrop name cannot be empty.")

        try:
            x = int(self.entries["x"].get())
            y = int(self.entries["y"].get())
            width = int(self.entries["width"].get())
            height = int(self.entries["height"].get())
            depth = int(self.entries["depth"].get())

        except ValueError:
            raise ValueError(
                "Enter valid whole numbers for all numeric fields."
            )

        if not (0 <= x < self.cols):
            raise ValueError("X position must be between 0 and 11.")

        if not (0 <= y < self.rows):
            raise ValueError("Y position must be between 0 and 7.")

        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")

        if x + width > self.cols:
            raise ValueError("Backdrop exceeds stage width.")

        if y + height > self.rows:
            raise ValueError("Backdrop exceeds stage height.")

        if not (1 <= depth <= 10):
            raise ValueError("Depth level must be between 1 and 10.")

        return {
            "name": name,
            "x": x,
            "y": y,
            "width": width,
            "height": height,
            "depth": depth
        }

    # ======================================
    # ADD BACKDROP
    # ======================================

    def add_backdrop(self):

        try:
            item = self.get_input()

            item["id"] = self.next_id
            self.next_id += 1

            self.backdrops.append(item)

            self.refresh()

            self.clear_inputs()

            self.status.config(text="Status: Backdrop added")

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    # ======================================
    # SELECT BACKDROP
    # ======================================

    def select_from_inventory(self, event=None):

        selection = self.inventory.curselection()

        if not selection:
            return

        index = selection[0]
        self.selected_id = self.backdrops[index]["id"]

        item = self.backdrops[index]

        values = {
            "name": item["name"],
            "x": item["x"],
            "y": item["y"],
            "width": item["width"],
            "height": item["height"],
            "depth": item["depth"]
        }

        self.clear_inputs()

        for key, value in values.items():
            self.entries[key].insert(0, str(value))

        self.draw_stage()

    # ======================================
    # UPDATE BACKDROP
    # ======================================

    def update_backdrop(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Select a backdrop first."
            )
            return

        try:
            values = self.get_input()

            for item in self.backdrops:

                if item["id"] == self.selected_id:
                    item.update(values)
                    break

            self.refresh()
            self.status.config(text="Status: Backdrop updated")

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    # ======================================
    # REMOVE BACKDROP
    # ======================================

    def remove_backdrop(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Select a backdrop to remove."
            )
            return

        self.backdrops = [
            item for item in self.backdrops
            if item["id"] != self.selected_id
        ]

        self.selected_id = None

        self.refresh()
        self.clear_inputs()

        self.status.config(text="Status: Backdrop removed")

    # ======================================
    # DRAG AND DROP
    # ======================================

    def start_drag(self, event):

        x = event.x
        y = event.y

        clicked = self.canvas.find_overlapping(
            x, y, x, y
        )

        for canvas_id in reversed(clicked):

            tags = self.canvas.gettags(canvas_id)

            for tag in tags:

                if tag.startswith("item_"):

                    self.selected_id = int(
                        tag.replace("item_", "")
                    )

                    item = next(
                        b for b in self.backdrops
                        if b["id"] == self.selected_id
                    )

                    self.dragging = True

                    self.drag_offset = (
                        x - item["x"] * self.cell_w,
                        y - (item["y"] * self.cell_h + 35)
                    )

                    self.refresh()
                    return

        self.selected_id = None
        self.dragging = False
        self.refresh()

    def drag_backdrop(self, event):

        if not self.dragging or self.selected_id is None:
            return

        item = next(
            b for b in self.backdrops
            if b["id"] == self.selected_id
        )

        new_x = round(
            (event.x - self.drag_offset[0]) / self.cell_w
        )

        new_y = round(
            (event.y - self.drag_offset[1] - 35) / self.cell_h
        )

        new_x = max(0, min(new_x, self.cols - item["width"]))
        new_y = max(0, min(new_y, self.rows - item["height"]))

        item["x"] = new_x
        item["y"] = new_y

        self.draw_stage()

    def stop_drag(self, event):

        if self.dragging:
            self.dragging = False
            self.refresh()
            self.status.config(text="Status: Position updated")

    # ======================================
    # STATISTICS AND INVENTORY
    # ======================================

    def refresh(self):

        self.inventory.delete(0, tk.END)

        for item in self.backdrops:

            self.inventory.insert(
                tk.END,
                f"#{item['id']} | {item['name']} | "
                f"Depth {item['depth']}"
            )

        total = len(self.backdrops)

        depths = set(
            item["depth"] for item in self.backdrops
        )

        front = sum(
            1 for item in self.backdrops
            if item["depth"] >= 6
        )

        rear = sum(
            1 for item in self.backdrops
            if item["depth"] <= 5
        )

        self.stat_labels["total"].config(text=str(total))
        self.stat_labels["depth"].config(text=str(len(depths)))
        self.stat_labels["front"].config(text=str(front))
        self.stat_labels["rear"].config(text=str(rear))

        self.draw_stage()

    # ======================================
    # CLEAR INPUTS
    # ======================================

    def clear_inputs(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

    # ======================================
    # CLEAR CURRENT STAGE
    # ======================================

    def clear_stage(self):

        if not self.backdrops:
            return

        if messagebox.askyesno(
            "Confirm",
            "Remove all backdrops from the current stage?"
        ):

            self.backdrops.clear()
            self.selected_id = None

            self.clear_inputs()
            self.refresh()

            self.status.config(text="Status: Stage cleared")

    # ======================================
    # RESET
    # ======================================

    def reset_stage(self):

        if messagebox.askyesno(
            "Reset Stage",
            "Reset all backdrops and IDs?"
        ):

            self.backdrops.clear()
            self.selected_id = None
            self.next_id = 1

            self.clear_inputs()
            self.refresh()

            self.status.config(text="Status: Stage reset")

    # ======================================
    # SAVE JSON
    # ======================================

    def save_layout(self):

        path = filedialog.asksaveasfilename(
            defaultextension=".json",
            initialfile=self.data_file,
            filetypes=[("JSON Files", "*.json")]
        )

        if not path:
            return

        try:

            data = {
                "project": "Stage Backdrop Depth Grid",
                "columns": self.cols,
                "rows": self.rows,
                "backdrops": self.backdrops
            }

            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

            messagebox.showinfo(
                "Success",
                "Backdrop layout saved successfully."
            )

            self.status.config(text="Status: Layout saved")

        except (OSError, TypeError) as error:
            messagebox.showerror("Save Error", str(error))

    # ======================================
    # LOAD JSON
    # ======================================

    def load_layout(self):

        path = filedialog.askopenfilename(
            filetypes=[("JSON Files", "*.json")]
        )

        if not path:
            return

        try:

            with open(path, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Invalid layout format.")

            if data.get("project") != "Stage Backdrop Depth Grid":
                raise ValueError("This is not a valid project layout.")

            loaded = data.get("backdrops")

            if not isinstance(loaded, list):
                raise ValueError("Invalid backdrop inventory.")

            ids = set()

            for item in loaded:

                if not isinstance(item, dict):
                    raise ValueError("Invalid backdrop record.")

                required = {
                    "id", "name", "x", "y",
                    "width", "height", "depth"
                }

                if not required.issubset(item):
                    raise ValueError("Backdrop data is incomplete.")

                if (
                    not isinstance(item["id"], int)
                    or isinstance(item["id"], bool)
                    or item["id"] <= 0
                ):
                    raise ValueError("Invalid backdrop ID.")

                if item["id"] in ids:
                    raise ValueError("Duplicate backdrop ID.")

                ids.add(item["id"])

                if not isinstance(item["name"], str) or not item["name"].strip():
                    raise ValueError("Invalid backdrop name.")

                for key in ["x", "y", "width", "height", "depth"]:
                    if (
                        not isinstance(item[key], int)
                        or isinstance(item[key], bool)
                    ):
                        raise ValueError("Invalid numeric backdrop value.")

                if not (
                    0 <= item["x"] < self.cols
                    and 0 <= item["y"] < self.rows
                    and item["width"] > 0
                    and item["height"] > 0
                    and item["x"] + item["width"] <= self.cols
                    and item["y"] + item["height"] <= self.rows
                    and 1 <= item["depth"] <= 10
                ):
                    raise ValueError("Backdrop is outside valid stage limits.")

            self.backdrops = loaded
            self.next_id = max(ids, default=0) + 1
            self.selected_id = None

            self.clear_inputs()
            self.refresh()

            messagebox.showinfo(
                "Success",
                "Backdrop layout loaded successfully."
            )

            self.status.config(text="Status: Layout loaded")

        except (OSError, json.JSONDecodeError, ValueError, TypeError) as error:
            messagebox.showerror("Load Error", str(error))


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    app = StageBackdropDepthGrid(root)

    root.mainloop()
