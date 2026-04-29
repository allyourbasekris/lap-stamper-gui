"""LAP Stamper GUI — Tkinter desktop application."""
from __future__ import annotations

import sys
import threading
import webbrowser
from datetime import datetime
from pathlib import Path

try:
    import fitz
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox
except ImportError as _e:
    raise SystemExit(f"Missing dependency: {_e.name}. Run: pip install -r app/requirements.txt") from _e

try:
    from .pdf_stamper import process_lpa
    from .config import AVAILABLE_OFFICES, OFFICE_NAMES, DEFAULT_SCALE
except ImportError:
    from pdf_stamper import process_lpa
    from config import AVAILABLE_OFFICES, OFFICE_NAMES, DEFAULT_SCALE


class LAPStamperGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("LAP Stamper — BHP Law")
        self.root.geometry("680x520")
        self.root.minsize(580, 460)

        self._configure_dpi()
        self._setup_styles()
        self._build_ui()

        self.output_path: Path | None = None

    # ------------------------------------------------------------------
    # Visual setup
    # ------------------------------------------------------------------
    def _configure_dpi(self) -> None:
        if sys.platform == "win32":
            try:
                from ctypes import windll
                windll.shcore.SetProcessDpiAwareness(1)
            except Exception:
                pass

    def _setup_styles(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("vista")
        except tk.TclError:
            style.theme_use("clam")

        self.colors = {
            "primary": "#1a365d",
            "secondary": "#2c5282",
            "accent": "#3182ce",
            "bg": "#f7fafc",
        }

        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"), foreground=self.colors["primary"])
        style.configure("Subtitle.TLabel", font=("Segoe UI", 10), foreground="#4a5568")
        style.configure("Header.TLabel", font=("Segoe UI", 11, "bold"), foreground=self.colors["secondary"])
        style.configure("Action.TButton", font=("Segoe UI", 11, "bold"))
        style.configure("Secondary.TButton", font=("Segoe UI", 9))

    # ------------------------------------------------------------------
    # Widgets
    # ------------------------------------------------------------------
    def _build_ui(self) -> None:
        main = ttk.Frame(self.root, padding="25")
        main.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main.columnconfigure(1, weight=1)

        # ---- Title row ------------------------------------------------
        ttk.Label(main, text="LAP Stamper", style="Title.TLabel").grid(
            row=0, column=0, columnspan=3, sticky=tk.W, pady=(0, 4)
        )
        ttk.Label(main, text="Certify LPA documents with solicitor stamps on every page.",
                  style="Subtitle.TLabel", wraplength=620).grid(
            row=1, column=0, columnspan=3, sticky=tk.W, pady=(0, 20)
        )

        # ---- PDF file -------------------------------------------------
        ttk.Label(main, text="LPA PDF:", style="Header.TLabel").grid(row=2, column=0, sticky=tk.W, pady=6)
        self.file_var = tk.StringVar()
        file_entry = ttk.Entry(main, textvariable=self.file_var)
        file_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=6, pady=6)
        ttk.Button(main, text="Browse…", command=self._browse_file).grid(
            row=2, column=2, sticky=tk.W, pady=6
        )

        # ---- Office ---------------------------------------------------
        ttk.Label(main, text="Office:", style="Header.TLabel").grid(row=3, column=0, sticky=tk.W, pady=6)
        self.office_labels = [f"{OFFICE_NAMES[k]} ({k.title()})" for k in AVAILABLE_OFFICES]
        self.office_map = dict(zip(self.office_labels, AVAILABLE_OFFICES))
        self.office_var = tk.StringVar(value=self.office_labels[0])
        ttk.Combobox(main, textvariable=self.office_var, values=self.office_labels,
                     state="readonly", width=45).grid(row=3, column=1, columnspan=2,
                                                      sticky=tk.W, padx=6, pady=6)

        # ---- Fee Earner -----------------------------------------------
        ttk.Label(main, text="Fee Earner:", style="Header.TLabel").grid(row=4, column=0, sticky=tk.W, pady=6)
        self.fee_var = tk.StringVar()
        ttk.Entry(main, textvariable=self.fee_var).grid(row=4, column=1, columnspan=2,
                                                         sticky=(tk.W, tk.E), padx=6, pady=6)
        ttk.Label(main, text="Full name as it will appear on the stamp.",
                  foreground="#718096", font=("Segoe UI", 9)).grid(
            row=5, column=1, columnspan=2, sticky=tk.W, padx=6)

        # ---- Date -----------------------------------------------------
        ttk.Label(main, text="Date:", style="Header.TLabel").grid(row=6, column=0, sticky=tk.W, pady=6)
        self.date_var = tk.StringVar(value=datetime.now().strftime("%d/%m/%Y"))
        ttk.Entry(main, textvariable=self.date_var, width=15).grid(
            row=6, column=1, columnspan=2, sticky=tk.W, padx=6, pady=6
        )
        ttk.Label(main, text="DD/MM/YYYY", foreground="#718096",
                  font=("Segoe UI", 9)).grid(row=7, column=1, columnspan=2, sticky=tk.W, padx=6)

        # ---- Scale ----------------------------------------------------
        ttk.Label(main, text="Scale:", style="Header.TLabel").grid(row=8, column=0, sticky=tk.W, pady=6)
        scale_frame = ttk.Frame(main)
        scale_frame.grid(row=8, column=1, columnspan=2, sticky=tk.W, padx=6, pady=6)
        self.scale_var = tk.DoubleVar(value=DEFAULT_SCALE)
        ttk.Scale(scale_frame, from_=0.75, to=0.98, variable=self.scale_var,
                  orient=tk.HORIZONTAL, length=220,
                  command=lambda v: self.scale_lbl.config(text=f"{float(v):.0%}")).pack(side=tk.LEFT)
        self.scale_lbl = ttk.Label(scale_frame, text=f"{DEFAULT_SCALE:.0%}", width=5)
        self.scale_lbl.pack(side=tk.LEFT, padx=10)

        # ---- Buttons --------------------------------------------------
        btn_frame = ttk.Frame(main)
        btn_frame.grid(row=9, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(25, 10))
        btn_frame.columnconfigure(0, weight=1)

        self.process_btn = ttk.Button(btn_frame, text="Process LPA", command=self._process,
                                      style="Action.TButton")
        self.process_btn.grid(row=0, column=1, padx=6)

        self.open_btn = ttk.Button(btn_frame, text="Open Output Folder", command=self._open_output,
                                   style="Secondary.TButton", state="disabled")
        self.open_btn.grid(row=0, column=2, padx=6)

        # ---- Progress -------------------------------------------------
        self.progress = ttk.Progressbar(main, mode="indeterminate")
        self.progress.grid(row=10, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        self.progress.grid_remove()

        # ---- Status ---------------------------------------------------
        self.status_var = tk.StringVar(value="Ready — select a PDF to begin.")
        self.status_lbl = ttk.Label(main, textvariable=self.status_var, foreground="#38a169",
                                    wraplength=620, font=("Segoe UI", 10, "bold"))
        self.status_lbl.grid(row=11, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------
    def _browse_file(self) -> None:
        path = filedialog.askopenfilename(
            title="Select LPA PDF",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        if path:
            self.file_var.set(path)

    def _get_office_key(self) -> str:
        return self.office_map.get(self.office_var.get(), AVAILABLE_OFFICES[0])

    def _process(self) -> None:
        input_path = Path(self.file_var.get())
        if not input_path.is_file() or input_path.suffix.lower() != ".pdf":
            messagebox.showerror("Invalid file", "Please select a valid PDF file.")
            return

        fee_earner = self.fee_var.get().strip()
        if not fee_earner:
            messagebox.showerror("Missing information", "Please enter the Fee Earner name.")
            return

        self.process_btn.config(state="disabled")
        self.open_btn.config(state="disabled")
        self.progress.grid()
        self.progress.start()
        self.status_var.set("Processing… Page 1 of ?")
        self.status_lbl.config(foreground="#3182ce")

        office = self._get_office_key()
        date_str = self.date_var.get()
        scale = self.scale_var.get()

        def on_progress(page_num: int, total: int) -> None:
            self.root.after(0, lambda: self.status_var.set(
                f"Processing… Page {page_num} of {total}"
            ))

        def worker() -> None:
            try:
                output, warnings = process_lpa(input_path, None, fee_earner,
                                                 office, date_str, scale,
                                                 progress_callback=on_progress)
                self.root.after(0, self._on_success, output, warnings)
            except Exception as exc:
                self.root.after(0, self._on_error, str(exc))

        threading.Thread(target=worker, daemon=True).start()

    def _on_success(self, output: Path, warnings: list[str]) -> None:
        self.progress.stop()
        self.progress.grid_remove()
        self.process_btn.config(state="normal")
        self.open_btn.config(state="normal")
        self.output_path = output
        self.status_var.set(f"✅ Certified copy saved to:\n{output}")
        self.status_lbl.config(foreground="#38a169")
        if warnings:
            messagebox.showwarning("Stamp sizing warning",
                                   "\n".join(warnings))

    def _on_error(self, msg: str) -> None:
        self.progress.stop()
        self.progress.grid_remove()
        self.process_btn.config(state="normal")
        self.status_var.set(f"❌ Error: {msg}")
        self.status_lbl.config(foreground="#e53e3e")
        messagebox.showerror("Processing Error", msg)

    def _open_output(self) -> None:
        if not self.output_path:
            return
        folder = str(self.output_path.parent)
        if sys.platform == "win32":
            import subprocess
            subprocess.run(["explorer", folder])
        else:
            webbrowser.open(f"file:///{folder}")


def main() -> None:
    root = tk.Tk()
    LAPStamperGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
