
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
import subprocess
import math
import re

from PIL import Image, ImageTk
from main import generate_data


class BLDCApp:

    def __init__(self, root):

        self.root = root
        self.root.title("BLDC Simulation & Visualization")
        self.root.geometry("1350x820")
        self.root.minsize(1100, 700)
        self.root.configure(bg="#F4F7F5")

        self.project_dir = Path(__file__).resolve().parent
        self.gnuplot_dir = self.project_dir / "gnuplot"
        self.output_dir = self.project_dir / "output"
        self.output_dir.mkdir(exist_ok=True)

        self.gnuplot_exe = (
            r"C:\Program Files\gnuplot\bin\gnuplot.exe"
        )

        self.green = "#16845C"
        self.dark_green = "#106644"
        self.bg_color = "#F4F7F5"
        self.white = "#FFFFFF"
        self.text_color = "#26352E"

        self.default_parameters = {
            "Momen Inersia (J)": "0.0001",
            "Torsi Motor (tau_m)": "0.542705624",
            "Koefisien Hambat (kQ)": "1.266913754e-6",
            "Durasi Simulasi (s)": "1.0"
        }

        self.parameter_entries = {}
        self.result_labels = {}

        self.current_plot = "plot1.plt"
        self.graph_image_original = None
        self.graph_photo = None
        self.graph_buttons_widgets = {}

        self.create_header()
        self.create_main_layout()
        self.create_sidebar()
        self.create_parameter_panel()
        self.create_graph_area()

    # =====================================
    # HEADER
    # =====================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg=self.dark_green,
            height=65
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="BLDC SIMULATION & VISUALIZATION",
            bg=self.dark_green,
            fg=self.white,
            font=("Segoe UI", 17, "bold")
        ).pack(side="left", padx=25, pady=15)

        tk.Label(
            header,
            text="UAV Propulsion System",
            bg=self.dark_green,
            fg="#D5EDE1",
            font=("Segoe UI", 10)
        ).pack(side="right", padx=25)

    # =====================================
    # MAIN LAYOUT
    # =====================================

    def create_main_layout(self):

        self.main_frame = tk.Frame(
            self.root,
            bg=self.bg_color
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

    # =====================================
    # SIDEBAR
    # =====================================

    def create_sidebar(self):

        self.sidebar = tk.Frame(
            self.main_frame,
            bg=self.white,
            width=205
        )

        self.sidebar.pack(
            side="left",
            fill="y",
            padx=(0, 10)
        )

        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="MENU GRAFIK",
            bg=self.white,
            fg=self.dark_green,
            font=("Segoe UI", 11, "bold")
        ).pack(
            anchor="w",
            padx=15,
            pady=(20, 15)
        )

        self.graph_buttons = [
            ("1. Kecepatan Sudut", "plot1.plt"),
            ("2. Variasi Inersia", "plot2.plt"),
            ("3. Variasi Hambat", "plot3.plt"),
            ("4. Percepatan Sudut", "plot4.plt"),
            ("5. Verifikasi Model", "plot5.plt")
        ]

        for title, filename in self.graph_buttons:

            button = tk.Button(
                self.sidebar,
                text=title,
                anchor="w",
                bg="#E8F3ED",
                fg=self.text_color,
                activebackground=self.green,
                activeforeground=self.white,
                relief="flat",
                font=("Segoe UI", 9),
                padx=10,
                pady=12,
                cursor="hand2",
                command=lambda f=filename: self.show_graph(f)
            )

            button.pack(
                fill="x",
                padx=10,
                pady=4
            )

            self.graph_buttons_widgets[filename] = button

        tk.Label(
            self.sidebar,
            text="Pilih grafik untuk\nmelihat hasil visualisasi.",
            bg=self.white,
            fg="#82938A",
            font=("Segoe UI", 8),
            justify="left"
        ).pack(
            anchor="w",
            padx=15,
            pady=20
        )

    # =====================================
    # PANEL PARAMETER
    # =====================================

    def create_parameter_panel(self):

        self.parameter_panel = tk.Frame(
            self.main_frame,
            bg=self.white,
            width=245
        )

        self.parameter_panel.pack(
            side="left",
            fill="y",
            padx=(0, 10)
        )

        self.parameter_panel.pack_propagate(False)

        tk.Label(
            self.parameter_panel,
            text="PARAMETER SIMULASI",
            bg=self.white,
            fg=self.dark_green,
            font=("Segoe UI", 11, "bold")
        ).pack(
            anchor="w",
            padx=15,
            pady=(20, 20)
        )

        for label, value in self.default_parameters.items():

            tk.Label(
                self.parameter_panel,
                text=label,
                bg=self.white,
                fg=self.text_color,
                font=("Segoe UI", 9)
            ).pack(
                anchor="w",
                padx=15,
                pady=(8, 3)
            )

            entry = tk.Entry(
                self.parameter_panel,
                font=("Segoe UI", 10),
                relief="solid",
                bd=1
            )

            entry.insert(0, value)

            entry.pack(
                fill="x",
                padx=15,
                ipady=6
            )

            self.parameter_entries[label] = entry

        self.run_button = tk.Button(
            self.parameter_panel,
            text="JALANKAN SIMULASI",
            bg=self.green,
            fg=self.white,
            activebackground=self.dark_green,
            activeforeground=self.white,
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            pady=12,
            cursor="hand2",
            command=self.run_simulation
        )

        self.run_button.pack(
            fill="x",
            padx=15,
            pady=(25, 8)
        )

        tk.Button(
            self.parameter_panel,
            text="RESET PARAMETER",
            bg="#E8F3ED",
            fg=self.dark_green,
            relief="flat",
            font=("Segoe UI", 9),
            pady=10,
            cursor="hand2",
            command=self.reset_parameters
        ).pack(
            fill="x",
            padx=15
        )

    # =====================================
    # AREA HASIL DAN GRAFIK
    # =====================================

    def create_graph_area(self):

        self.graph_area = tk.Frame(
            self.main_frame,
            bg=self.bg_color
        )

        self.graph_area.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Judul hasil

        tk.Label(
            self.graph_area,
            text="HASIL SIMULASI",
            bg=self.bg_color,
            fg=self.dark_green,
            font=("Segoe UI", 12, "bold")
        ).pack(
            anchor="w",
            pady=(0, 10)
        )

        # Kartu hasil

        self.result_frame = tk.Frame(
            self.graph_area,
            bg=self.bg_color
        )

        self.result_frame.pack(
            fill="x",
            pady=(0, 12)
        )

        result_items = [
            ("RPM AKHIR", "rpm"),
            ("KECEPATAN SUDUT", "omega"),
            ("PERCEPATAN AWAL", "alpha"),
            ("WAKTU t95", "t95"),
            ("TORSI MOTOR", "torque"),
            ("KOEFISIEN HAMBAT", "kq")
        ]

        for i, (title, key) in enumerate(result_items):

            card = tk.Frame(
                self.result_frame,
                bg=self.white,
                highlightbackground="#DCE9E1",
                highlightthickness=1
            )

            card.grid(
                row=i // 3,
                column=i % 3,
                sticky="nsew",
                padx=4,
                pady=4
            )

            tk.Label(
                card,
                text=title,
                bg=self.white,
                fg="#718078",
                font=("Segoe UI", 8, "bold")
            ).pack(
                anchor="w",
                padx=10,
                pady=(10, 3)
            )

            value_label = tk.Label(
                card,
                text="—",
                bg=self.white,
                fg=self.dark_green,
                font=("Segoe UI", 13, "bold")
            )

            value_label.pack(
                anchor="w",
                padx=10,
                pady=(0, 10)
            )

            self.result_labels[key] = value_label

        for col in range(3):
            self.result_frame.grid_columnconfigure(
                col,
                weight=1
            )

        # Judul grafik

        self.graph_title = tk.Label(
            self.graph_area,
            text="VISUALISASI GRAFIK",
            bg=self.bg_color,
            fg=self.dark_green,
            font=("Segoe UI", 12, "bold")
        )

        self.graph_title.pack(
            anchor="w",
            pady=(5, 8)
        )

        # Area gambar grafik

        self.graph_container = tk.Frame(
            self.graph_area,
            bg=self.white,
            highlightbackground="#DCE9E1",
            highlightthickness=1
        )

        self.graph_container.pack(
            fill="both",
            expand=True
        )

        self.graph_label = tk.Label(
            self.graph_container,
            text="Jalankan simulasi, kemudian pilih grafik.",
            bg=self.white,
            fg="#82938A",
            font=("Segoe UI", 12)
        )

        self.graph_label.pack(
            fill="both",
            expand=True
        )

        self.graph_container.bind(
            "<Configure>",
            self.resize_graph
        )

        # Status

        self.status_label = tk.Label(
            self.graph_area,
            text="Status: Aplikasi siap digunakan.",
            bg=self.bg_color,
            fg=self.dark_green,
            font=("Segoe UI", 9),
            anchor="w"
        )

        self.status_label.pack(
            fill="x",
            pady=(8, 0)
        )

    # =====================================
    # UPDATE ANGKA HASIL
    # =====================================

    def update_results(self, result, J, tau_m, kQ):

        rpm_akhir = result["rpm"][-1]
        omega_akhir = result["omega"][-1]
        alpha_awal = result["alpha"][0]

        t95 = result["t95"]

        if t95 is None:
            t95_text = "Tidak terdefinisi"
        else:
            t95_text = f"{t95:.4f} s"

        self.result_labels["rpm"].config(
            text=f"{rpm_akhir:.2f} RPM"
        )

        self.result_labels["omega"].config(
            text=f"{omega_akhir:.2f} rad/s"
        )

        self.result_labels["alpha"].config(
            text=f"{alpha_awal:.2f} rad/s²"
        )

        self.result_labels["t95"].config(
            text=t95_text,
            font=("Segoe UI", 10, "bold")
        )

        self.result_labels["torque"].config(
            text=f"{tau_m:.4f} Nm"
        )

        self.result_labels["kq"].config(
            text=f"{kQ:.3e}"
        )

    # =====================================
    # MENAMPILKAN GRAFIK DI GUI
    # =====================================

    def show_graph(self, filename):

        script_path = self.gnuplot_dir / filename

        if not Path(self.gnuplot_exe).exists():

            messagebox.showerror(
                "GNUplot tidak ditemukan",
                self.gnuplot_exe
            )
            return

        if not script_path.exists():

            messagebox.showerror(
                "File tidak ditemukan",
                str(script_path)
            )
            return

        try:

            # Membaca script GNUplot asli

            script = script_path.read_text(
                encoding="utf-8"
            )

            # Mengubah terminal Windows menjadi PNG

            lines = []

            for line in script.splitlines():

                stripped = line.strip().lower()

                if stripped.startswith("set terminal"):
                    lines.append(
                        "set terminal pngcairo size 1400,850 "
                        "enhanced font 'Arial,12'"
                    )

                elif stripped.startswith("set output"):
                    continue

                elif stripped.startswith("pause"):
                    continue

                else:
                    lines.append(line)

            # Pastikan terminal PNG tersedia

            if not any(
                line.strip().lower().startswith("set terminal")
                for line in lines
            ):

                lines.insert(
                    0,
                    "set terminal pngcairo size 1400,850 enhanced font 'Arial,12'"
                )

            image_path = self.output_dir / "gui_graph.png"

            output_command = (
                "set output '"
                + image_path.as_posix()
                + "'"
            )

            # Sisipkan output setelah terminal

            terminal_index = next(
                i for i, line in enumerate(lines)
                if line.strip().lower().startswith("set terminal")
            )

            lines.insert(
                terminal_index + 1,
                output_command
            )

            # Simpan script sementara

            temp_script = self.output_dir / "gui_plot.plt"

            temp_script.write_text(
                "\n".join(lines),
                encoding="utf-8"
            )

            # Jalankan GNUplot

            process = subprocess.run(
                [
                    self.gnuplot_exe,
                    str(temp_script)
                ],
                cwd=str(self.project_dir),
                capture_output=True,
                text=True,
                timeout=30
            )

            if process.returncode != 0:

                raise RuntimeError(
                    process.stderr or process.stdout
                )

            if not image_path.exists():

                raise RuntimeError(
                    "GNUplot tidak menghasilkan file gambar."
                )

            # Buka gambar hasil GNUplot

            self.graph_image_original = Image.open(
                image_path
            ).copy()

            self.current_plot = filename

            self.graph_title.config(
                text=filename.replace(".plt", "").upper()
            )

            self.highlight_button(filename)

            self.resize_graph()

            self.status_label.config(
                text=f"Grafik berhasil ditampilkan: {filename}"
            )

        except Exception as error:

            messagebox.showerror(
                "GNUplot Error",
                str(error)
            )

            self.status_label.config(
                text="Gagal menampilkan grafik."
            )

    # =====================================
    # RESIZE GAMBAR
    # =====================================

    def resize_graph(self, event=None):

        if self.graph_image_original is None:
            return

        width = self.graph_container.winfo_width() - 20
        height = self.graph_container.winfo_height() - 20

        if width < 50 or height < 50:
            return

        original = self.graph_image_original.copy()

        original.thumbnail(
            (width, height),
            Image.Resampling.LANCZOS
        )

        self.graph_photo = ImageTk.PhotoImage(
            original
        )

        self.graph_label.config(
            image=self.graph_photo,
            text=""
        )

    # =====================================
    # HIGHLIGHT MENU AKTIF
    # =====================================

    def highlight_button(self, selected):

        for filename, button in self.graph_buttons_widgets.items():

            if filename == selected:

                button.config(
                    bg=self.green,
                    fg=self.white
                )

            else:

                button.config(
                    bg="#E8F3ED",
                    fg=self.text_color
                )

    # =====================================
    # RESET PARAMETER
    # =====================================

    def reset_parameters(self):

        for label, value in self.default_parameters.items():

            entry = self.parameter_entries[label]

            entry.delete(0, tk.END)
            entry.insert(0, value)

        self.status_label.config(
            text="Parameter dikembalikan ke nilai awal."
        )

    # =====================================
    # JALANKAN SIMULASI
    # =====================================

    def run_simulation(self):

        try:

            J = float(
                self.parameter_entries[
                    "Momen Inersia (J)"
                ].get()
            )

            tau_m = float(
                self.parameter_entries[
                    "Torsi Motor (tau_m)"
                ].get()
            )

            kQ = float(
                self.parameter_entries[
                    "Koefisien Hambat (kQ)"
                ].get()
            )

            duration = float(
                self.parameter_entries[
                    "Durasi Simulasi (s)"
                ].get()
            )

            values = [J, tau_m, kQ, duration]

            if not all(math.isfinite(v) for v in values):

                raise ValueError(
                    "Semua parameter harus berupa angka hingga."
                )

            if J <= 0 or tau_m <= 0 or kQ < 0 or duration <= 0:

                raise ValueError(
                    "J, torsi, dan durasi harus positif. "
                    "Koefisien hambat tidak boleh negatif."
                )

            self.run_button.config(
                state="disabled",
                text="MEMPROSES..."
            )

            self.status_label.config(
                text="Sedang menjalankan simulasi..."
            )

            self.root.update_idletasks()

            # Jalankan simulasi

            result = generate_data(
                J=J,
                tau_m=tau_m,
                kQ=kQ,
                t_end=duration
            )

            # Tampilkan hasil angka

            self.update_results(
                result,
                J,
                tau_m,
                kQ
            )

            # Perbarui grafik yang sedang dipilih

            self.show_graph(self.current_plot)

            self.status_label.config(
                text="Simulasi berhasil. Hasil dan grafik telah diperbarui."
            )

        except ValueError as error:

            messagebox.showerror(
                "Parameter Tidak Valid",
                str(error)
            )

            self.status_label.config(
                text="Simulasi gagal: parameter tidak valid."
            )

        except Exception as error:

            messagebox.showerror(
                "Simulation Error",
                str(error)
            )

            self.status_label.config(
                text="Terjadi kesalahan saat simulasi."
            )

        finally:

            self.run_button.config(
                state="normal",
                text="JALANKAN SIMULASI"
            )


# =====================================
# PROGRAM UTAMA
# =====================================

if __name__ == "__main__":

    root = tk.Tk()

    app = BLDCApp(root)

    root.mainloop()
