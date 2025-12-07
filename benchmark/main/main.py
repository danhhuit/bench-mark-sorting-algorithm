import random
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.animation as animation
MAX_VAL = 10000
MIN_VAL = -10000
from model import (
    random_array, random_unique_array, sorted_array, reverse_sorted_array,
    nearly_sorted_array, many_duplicates_array, constant_array, negative_array,
    sawtooth_array, zigzag_array, patterned_array, run_all_algorithms, random_string_array
)


class SortingCompareApp:
    def __init__(self, root):
        self.root = root
        root.title("Sorting Algorithms — Dashboard (using model.py)")
        root.geometry("1400x900")
        root.configure(bg='#f0f0f0')

        style = ttk.Style()
        style.theme_use('clam')

        palette_bg = '#f7f9fb'
        palette_panel = '#ffffff'
        palette_primary = '#2E86AB'
        palette_secondary = '#6C63FF'
        # palette_success = '#2ECC71'
        palette_info = '#17A2B8'
        # palette_warning = '#F18F01'
        palette_danger = '#E74C3C'
        palette_text = '#2c3e50'
        palette_muted = '#95a5a6'

        root.configure(bg=palette_bg)

        style.configure('Custom.TFrame', background=palette_bg)
        style.configure('Title.TLabel', font=('Arial', 14, 'bold'), background=palette_bg, foreground=palette_text)
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'), background=palette_bg, foreground=palette_text)
        style.configure('TLabelframe', background=palette_panel, bordercolor=palette_muted)
        style.configure('TLabelframe.Label', background=palette_panel, foreground=palette_primary, font=('Arial', 11, 'bold'))

        style.configure('Primary.TButton', background=palette_primary, foreground='white')
        style.map('Primary.TButton', background=[('active', '#246b86')])
        style.configure('Secondary.TButton', background=palette_secondary, foreground='white')
        style.map('Secondary.TButton', background=[('active', '#5049d6')])
        style.configure('Info.TButton', background=palette_info, foreground='white')
        style.map('Info.TButton', background=[('active', '#128294')])
        style.configure('Danger.TButton', background=palette_danger, foreground='white')
        style.map('Danger.TButton', background=[('active', '#c0392b')])

        style.configure('TCombobox', fieldbackground='white', background='white', foreground=palette_text)
        style.configure('TEntry', fieldbackground='white', foreground=palette_text)

        style.configure('Treeview', background='white', fieldbackground='white', foreground=palette_text, rowheight=24)
        style.map('Treeview', background=[('selected', '#d6ebf7')])
        style.configure('Treeview.Heading', background=palette_panel, foreground=palette_primary, font=('Arial', 10, 'bold'))

        main_container = ttk.Frame(root, padding=10, style='Custom.TFrame')
        main_container.pack(fill=tk.BOTH, expand=True)

        frm_controls = ttk.LabelFrame(main_container, text="Input Configuration", padding=10)
        frm_controls.pack(side=tk.TOP, fill=tk.X, pady=(0, 10))

        control_row1 = ttk.Frame(frm_controls)
        control_row1.pack(fill=tk.X, pady=5)

        ttk.Label(control_row1, text="Mode:").pack(side=tk.LEFT, padx=(0, 5))
        self.run_mode = ttk.Combobox(control_row1, values=["STANDARD", "OPTIMIZED"], state="readonly", width=18)
        self.run_mode.current(0)
        self.run_mode.pack(side=tk.LEFT, padx=(0, 20))

        ttk.Label(control_row1, text="Input mode:").pack(side=tk.LEFT, padx=(0, 5))
        self.input_mode = ttk.Combobox(control_row1, values=["SIZE", "PASTE"], state="readonly", width=18)
        self.input_mode.current(0)
        self.input_mode.pack(side=tk.LEFT, padx=(0, 20))

        ttk.Label(control_row1, text="Size of array:").pack(side=tk.LEFT, padx=(0, 5))
        self.entry_n = ttk.Entry(control_row1, width=8)
        self.entry_n.insert(0, "0")
        self.entry_n.pack(side=tk.LEFT, padx=(0, 20))

        ttk.Label(control_row1, text="Type of array:").pack(side=tk.LEFT, padx=(0, 5))
        self.data_type = ttk.Combobox(control_row1, values=[
            "Random (with dup)", "Random (unique)", "Sorted", "Reverse Sorted", "Negative",
            "Nearly Sorted", "Many Duplicates", "Constant", "Sawtooth", "Zigzag", "Patterned", "String"
        ], state="readonly", width=20)
        self.data_type.current(0)
        self.data_type.pack(side=tk.LEFT, padx=(0, 20))

        self.btn_generate = ttk.Button(control_row1, text="GENERATE", command=self.on_generate, style='Info.TButton')
        self.btn_generate.pack(side=tk.LEFT, padx=(0, 10))

        ttk.Label(frm_controls, text="Input array:").pack(anchor="w", pady=(10, 5))
        self.txt_array = tk.Text(frm_controls, height=3, width=100, font=('Consolas', 9))
        self.txt_array.pack(fill=tk.X, pady=(0, 10))

        button_row = ttk.Frame(frm_controls)
        button_row.pack(fill=tk.X)

        self.sort_order = ttk.Combobox(button_row, values=["ASCENDING", "DESCENDING"], state="readonly", width=12)
        self.sort_order.current(0)
        self.sort_order.pack(side=tk.LEFT, padx=(0, 20))

        self.btn_run = ttk.Button(button_row, text="RUN", command=self.on_run, style='Primary.TButton')
        self.btn_run.pack(side=tk.LEFT, padx=(0, 10))

        self.btn_reset = ttk.Button(button_row, text="RESET", command=self.on_reset, style='Danger.TButton')
        self.btn_reset.pack(side=tk.LEFT, padx=(0, 10))

        self.btn_export = ttk.Button(button_row, text="EXPORT", command=self.on_export, style='Secondary.TButton')
        self.btn_export.pack(side=tk.LEFT)

        paned_window = ttk.PanedWindow(main_container, orient=tk.HORIZONTAL)
        paned_window.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        left_panel = ttk.Frame(paned_window)
        paned_window.add(left_panel, weight=1)

        frm_table = ttk.LabelFrame(left_panel, text="Detailed Metrics", padding=10)
        frm_table.pack(fill=tk.X, pady=(0, 10))

        cols = ("Algorithm", "Time (ms)", "Comparisons", "Swaps/Moves", "Memory (KB)")
        self.tree = ttk.Treeview(frm_table, columns=cols, show="headings", height=3)
        for c in cols:
            self.tree.heading(c, text=c, command=lambda col=c: self.sort_treeview(col))
            self.tree.column(c, width=120, anchor="center")

        scrollbar_table = ttk.Scrollbar(frm_table, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar_table.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_table.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.tag_configure('oddrow', background='#f9fbfd')
        self.tree.tag_configure('evenrow', background='#eef6fb')

        frm_sorted = ttk.LabelFrame(left_panel, text="Sorted Array Results", padding=10)
        frm_sorted.pack(fill=tk.BOTH, expand=True)

        algo_frame = ttk.Frame(frm_sorted)
        algo_frame.pack(fill=tk.X, pady=(0, 5))


        ttk.Label(algo_frame, text="Sorted array:").pack(side=tk.LEFT, padx=(0, 10))

        text_frame = ttk.Frame(frm_sorted)
        text_frame.pack(fill=tk.BOTH, expand=True)

        self.txt_sorted = tk.Text(text_frame, height=6, width=120, state='disabled',
                                 font=('Consolas', 9), wrap=tk.WORD)
        scrollbar_sorted = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.txt_sorted.yview)
        self.txt_sorted.configure(yscrollcommand=scrollbar_sorted.set)

        self.txt_sorted.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_sorted.pack(side=tk.RIGHT, fill=tk.Y)

        right_panel = ttk.Frame(paned_window)
        paned_window.add(right_panel, weight=2)

        frm_charts = ttk.LabelFrame(right_panel, text="Performance Charts", padding=10)
        frm_charts.pack(fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(12, 8), dpi=100, facecolor='white')

        self.ax_time = self.fig.add_subplot(2, 2, 1)
        self.ax_comparisons = self.fig.add_subplot(2, 2, 2)
        self.ax_swaps = self.fig.add_subplot(2, 2, 3)
        self.ax_memory = self.fig.add_subplot(2, 2, 4)

        self.ax_time.set_title('Time (ms)', fontsize=12, fontweight='bold', color='#2E86AB')
        self.ax_comparisons.set_title('Comparisons', fontsize=12, fontweight='bold', color='#A23B72')
        self.ax_swaps.set_title('Swaps/Moves', fontsize=12, fontweight='bold', color='#F18F01')
        self.ax_memory.set_title('Memory (KB)', fontsize=12, fontweight='bold', color='#C73E1D')

        for ax in [self.ax_time, self.ax_comparisons, self.ax_swaps, self.ax_memory]:
            ax.grid(True, alpha=0.3)
            ax.set_facecolor('#fafafa')

        self.canvas = FigureCanvasTkAgg(self.fig, master=frm_charts)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.animation_objects = []
        self.current_results = None

        self.sort_column = None
        self.sort_reverse = False
        self.mode = None

        self.all_results = {}

        self.status = ttk.Label(main_container, text="Ready", relief=tk.SUNKEN, anchor="w", background='#e0e0e0')
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

        self.current_array = []


    # ===================== CONTROL STATE MANAGEMENT =====================
    def set_controls_state(self, running: bool):
        state_disable = "disabled"
        state_normal = "normal"
        state_readonly = "readonly"

        if running:
            self.input_mode.config(state=state_disable)
            self.run_mode.config(state=state_disable)
            self.entry_n.config(state=state_disable)
            self.data_type.config(state=state_disable)
            self.txt_array.config(state=state_disable)
            # self.sort_order.config(state=state_disable)
            self.btn_generate.config(state=state_disable)
            self.btn_run.config(state=state_disable)


            self.tree.unbind("<MouseWheel>")
            self.tree.unbind("<Button-4>")
            self.tree.unbind("<Button-5>")

            self.canvas.get_tk_widget().configure(state="disabled")

            self.btn_export.config(state=state_normal)
            self.btn_reset.config(state=state_normal)

        else:
            self.input_mode.config(state=state_readonly)
            self.run_mode.config(state=state_readonly)
            self.entry_n.config(state=state_readonly)
            self.data_type.config(state=state_readonly)
            self.txt_array.config(state=state_readonly)
            self.sort_order.config(state=state_readonly)
            self.btn_generate.config(state=state_readonly)
            self.btn_run.config(state=state_readonly)

            self.tree.config(selectmode="browse")
            for col in self.tree["columns"]:
                self.tree.heading(col, text=col, command=lambda c=col: self.sort_treeview(c))

            self.tree.bind("<MouseWheel>", lambda e: self.tree.yview_scroll(int(-1 * (e.delta / 120)), "units"))

            self.canvas.get_tk_widget().configure(state="normal")

            self.btn_export.config(state=state_normal)
            self.btn_reset.config(state=state_normal)

    # ===================== RESET UI =====================
    def on_reset(self):
        try:
            for anim in self.animation_objects:
                try:
                    anim.event_source.stop()
                except Exception:
                    pass
            self.animation_objects.clear()
        except Exception:
            self.animation_objects = []

        self.current_array = []

        try:
            self.txt_array.config(state='normal')
            self.txt_array.delete("1.0", tk.END)
        except Exception:
            pass

        try:
            self.input_mode.set("SIZE")
            self.data_type.set("Random (with dup)")
            self.entry_n.config(state='normal')
            self.entry_n.delete(0, tk.END)
            self.entry_n.insert(0, "0")
        except Exception:
            pass

        try:
            for i in self.tree.get_children():
                self.tree.delete(i)
        except Exception:
            pass

        try:
            self.clear_all_charts()
            self.canvas.draw()
        except Exception:
            pass

        try:
            self.txt_sorted.config(state='normal')
            self.txt_sorted.delete("1.0", tk.END)
            self.txt_sorted.config(state='disabled')
        except Exception:
            pass

        self.all_results = {}
        self.current_results = None

        self.sort_column = None
        self.sort_reverse = False

        self.status.config(text="Ready")

        try:
            self.set_controls_state(False)
        except Exception:
            try:
                self.input_mode.config(state="readonly")
                self.entry_n.config(state="normal")
                self.data_type.config(state="readonly")
                self.txt_array.config(state="normal")
                self.btn_generate.config(state="normal")
                self.btn_run.config(state="normal")
                self.btn_export.config(state="normal")
                self.btn_reset.config(state="normal")
            except Exception:
                pass

    # ===================== TABLE SORTING =====================
    def sort_treeview(self, col):
        items = [(self.tree.set(child, col), child) for child in self.tree.get_children('')]

        if self.sort_column == col:
            self.sort_reverse = not self.sort_reverse
        else:
            self.sort_reverse = False
            self.sort_column = col

        try:
            items.sort(key=lambda x: float(x[0]), reverse=self.sort_reverse)
        except ValueError:
            items.sort(key=lambda x: x[0], reverse=self.sort_reverse)

        for index, (val, child) in enumerate(items):
            self.tree.move(child, '', index)

        for c in self.tree['columns']:
            if c == col:
                direction = " ↓" if self.sort_reverse else " ↑"
                self.tree.heading(c, text=c + direction)
            else:
                self.tree.heading(c, text=c)

    # ===================== GENERATE INPUT =====================
    def on_generate(self):
        try:
            if self.input_mode.get() == "SIZE":
                n = int(self.entry_n.get())
                t = self.data_type.get()

                if t == "Random (with dup)":
                    self.current_array = random_array(n)
                elif t == "Random (unique)":
                    self.current_array = random_unique_array(n)
                elif t == "Sorted":
                    self.current_array = sorted_array(n)
                elif t == "Reverse Sorted":
                    self.current_array = reverse_sorted_array(n)
                elif t == "Nearly Sorted":
                    self.current_array = nearly_sorted_array(n)
                elif t == "Negative":
                    self.current_array = negative_array(n)
                elif t == "Many Duplicates":
                    self.current_array = many_duplicates_array(n)
                elif t == "Constant":
                    self.current_array = constant_array(n, value=random.randint(MIN_VAL, MAX_VAL))
                elif t == "Sawtooth":
                    self.current_array = sawtooth_array(n)
                elif t == "Zigzag":
                    self.current_array = zigzag_array(n)
                elif t == "Patterned":
                    self.current_array = patterned_array(n)
                elif t == "String":
                    self.current_array = random_string_array(n, 10)
                else:
                    self.current_array = random_array(n)

                self.txt_array.config(state='normal')
                self.txt_array.delete("1.0", tk.END)
                self.txt_array.insert(tk.END, " ".join(map(str, self.current_array)))
                self.status.config(text=f"Generated array of length {len(self.current_array)}")

            else:
                txt = self.txt_array.get("1.0", tk.END).strip()
                if not txt:
                    messagebox.showwarning("Missing", "Paste an array or generate first.")
                    return
                arr = [int(x) for x in txt.replace(",", " ").split()]
                self.current_array = arr
                self.entry_n.config(state='normal')
                self.entry_n.delete(0, tk.END)
                self.entry_n.insert(0, str(len(arr)))
                self.status.config(text=f"Pasted array of length {len(arr)}")

        except Exception as e:
            messagebox.showerror("Error", f"Invalid input: {e}")


    # ===================== RUN ALGORITHMS =====================
    def on_run(self):
        if not self.current_array:
            txt = self.txt_array.get("1.0", tk.END).strip()
            if not txt:
                messagebox.showwarning("No input", "Generate or paste an array first.")
                return
            try:
                self.current_array = [int(x) for x in txt.replace(",", " ").split()]
            except Exception as e:
                messagebox.showerror("Error parsing array: " + str(e))
                return

        self.set_controls_state(True)
        self.status.config(text="Running algorithms...")
        self.root.update_idletasks()


        try:
            order = self.sort_order.get()
            mode = self.run_mode.get()
            results = run_all_algorithms(self.current_array, order, mode)

        except Exception as e:
            messagebox.showerror("Run error", str(e))
            self.status.config(text="Error while running")
            self.set_controls_state(False)
            return

        self.all_results = results

        for i in self.tree.get_children():
            self.tree.delete(i)
        for idx, (algo, met) in enumerate(results.items()):
            tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
            self.tree.insert("", tk.END, values=(
                algo,
                f"{met.time_ms:.3f}",
                met.comparisons,
                met.swaps_or_moves,
                f"{met.mem_kb:.3f}"
            ), tags=(tag,))

        self.plot_separate_charts(results)

        self.show_sorted_array(results["QuickSort"].sorted_array)

        self.status.config(text="Run complete — metrics & chart updated.")

    # ===================== CLEAR ALL CHARTS =====================
    def clear_all_charts(self):
        for ax in [self.ax_time, self.ax_comparisons, self.ax_swaps, self.ax_memory]:
            ax.clear()
            ax.grid(True, alpha=0.3)
            ax.set_facecolor('#fafafa')

        # Reset titles
        self.ax_time.set_title('Time (ms)', fontsize=12, fontweight='bold', color='#2E86AB')
        self.ax_comparisons.set_title('Comparisons', fontsize=12, fontweight='bold', color='#A23B72')
        self.ax_swaps.set_title('Swaps/Moves', fontsize=12, fontweight='bold', color='#F18F01')
        self.ax_memory.set_title('Memory (KB)', fontsize=12, fontweight='bold', color='#C73E1D')

        self.fig.tight_layout(pad=2.0)
        self.canvas.draw()

    # ===================== PLOT SEPARATE CHARTS WITH ANIMATION =====================
    def plot_separate_charts(self, results):
        algos = list(results.keys())
        times = [results[a].time_ms for a in algos]
        comps = [results[a].comparisons for a in algos]
        swaps = [results[a].swaps_or_moves for a in algos]
        mems = [results[a].mem_kb for a in algos]

        # Store results for animation
        self.current_results = {
            'algos': algos,
            'times': times,
            'comps': comps,
            'swaps': swaps,
            'mems': mems
        }

        try:
            for anim in self.animation_objects:
                try:
                    anim.event_source.stop()
                except Exception:
                    pass
            self.animation_objects.clear()
        except Exception:
            self.animation_objects = []

        self.clear_all_charts()

        self.create_animated_chart(self.ax_time, times, algos, 'Time (ms)', '#2E86AB', 'ms')
        self.create_animated_chart(self.ax_comparisons, comps, algos, 'Comparisons', '#A23B72', 'count')
        self.create_animated_chart(self.ax_swaps, swaps, algos, 'Swaps/Moves', '#F18F01', 'count')
        self.create_animated_chart(self.ax_memory, mems, algos, 'Memory (KB)', '#C73E1D', 'KB')

        self.fig.tight_layout(pad=2.0)
        self.canvas.draw()

    def create_animated_chart(self, ax, data, labels, title, color, unit):
        ax.set_title(title, fontsize=12, fontweight='bold', color=color)
        ax.set_xticks(range(len(labels)))
        ax.set_xticklabels(labels, rotation=45, ha='right')
        ax.grid(True, alpha=0.3)
        ax.set_facecolor('#fafafa')

        bars = ax.bar(range(len(labels)), [0] * len(labels), color=color, alpha=0.7, edgecolor='white', linewidth=1)

        text_labels = [None] * len(labels)

        def animate(frame):
            for i, bar in enumerate(bars):
                if frame >= i * 10:
                    target_height = data[i]
                    current_height = bar.get_height()
                    new_height = current_height + (target_height - current_height) * 0.2
                    bar.set_height(new_height)

                    if frame >= i * 10 + 5 and text_labels[i] is None:
                        max_val = max(data) if data else 1
                        text_labels[i] = ax.text(bar.get_x() + bar.get_width()/2, new_height + max_val * 0.01,
                               f'{target_height:.2f}' if unit in ['ms', 'KB'] else f'{int(target_height)}',
                               ha='center', va='bottom', fontsize=9, fontweight='bold')

            max_val = max(data) if data else 1
            ax.set_ylim(0, max_val * 1.1)

            return bars

        anim = animation.FuncAnimation(self.fig, animate, frames=50, interval=50, repeat=False, blit=False)
        self.animation_objects.append(anim)


    # ===================== SHOW SORTED ARRAY =====================
    def show_sorted_array(self, arr):
        self.txt_sorted.config(state='normal')
        self.txt_sorted.delete("1.0", tk.END)

        s = " ".join(map(str, arr))
        self.txt_sorted.insert(tk.END, s)

        if arr:
            footer = f"\n\nStatistics: Min={min(arr)}, Max={max(arr)}, Range={max(arr) - min(arr)}"
            self.txt_sorted.insert(tk.END, footer)

        self.txt_sorted.config(state='disabled')

    # ===================== EXPORT CSV =====================
    def on_export(self):
        if not self.tree.get_children():
            messagebox.showwarning("No data", "No result data to export.")
            return
        file = filedialog.asksaveasfilename(defaultextension=".csv",
                                            filetypes=[("CSV files","*.csv"),("All files","*.*")])
        if not file:
            return
        try:
            with open(file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                headers = ["Algorithm", "Time (ms)", "Comparisons", "Swaps/Moves", "Memory (KB)"]
                writer.writerow(headers)
                for iid in self.tree.get_children():
                    writer.writerow(self.tree.item(iid)["values"])
            messagebox.showinfo("Exported", f"Saved to {file}")
        except Exception as e:
            messagebox.showerror("Export error", str(e))


# ===================== MAIN LOOP =====================
if __name__ == "__main__":
    root = tk.Tk()
    app = SortingCompareApp(root)
    root.mainloop()
