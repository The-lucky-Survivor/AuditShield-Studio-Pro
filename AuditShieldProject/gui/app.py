import customtkinter as ctk
from tkinter import filedialog, messagebox
import PyPDF2
from spellchecker import SpellChecker
from .windows import ActionPopup, SamplesWindow, AboutUsWindow
from core.handlers import SecurityHandler, ToneHandler, TechHandler, LinguisticHandler

class AuditShieldApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("AUDITSHIELD STUDIO Pro")
        self.geometry("1400x900")
        
        self.theme_map = {
            "Security": {"tag": "security", "color": "#FF4444"},   
            "Tone": {"tag": "tone", "color": "#FFB700"},       
            "Tech": {"tag": "tech", "color": "#00F5FF"},       
            "Linguistic": {"tag": "grammar", "color": "#FF00FF"} 
        }
        
        ctk.set_appearance_mode("dark")
        self.configure(fg_color="#000")

        self.original_text = ""  
        self.ignored_memory = set()
        self.ai_spellchecker = SpellChecker()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=300, fg_color="#0A0D14", border_width=1)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        ctk.CTkLabel(self.sidebar, text="AUDIT\nSHIELD", font=("Impact", 50), text_color="#00F5FF").pack(pady=40)
        
        self.check_vars = {}
        for name, data in self.theme_map.items():
            var = ctk.BooleanVar(value=True)
            cb = ctk.CTkCheckBox(self.sidebar, text=name, variable=var, fg_color=data["color"], text_color="#BBB")
            cb.pack(pady=10, padx=40, anchor="w")
            self.check_vars[name] = var

        self.btn_about = ctk.CTkButton(self.sidebar, text="👤 ABOUT & GUIDE", height=45, fg_color="transparent", border_width=1, border_color="#FFB700", text_color="#FFB700", font=("Segoe UI", 13, "bold"), command=self.open_about)
        self.btn_about.pack(side="top", pady=(30, 10), padx=20, fill="x")

        self.btn_samples = ctk.CTkButton(self.sidebar, text="🧪 SAMPLES HUB", height=45, fg_color="transparent", border_width=1, border_color="#00C853", text_color="#00C853", font=("Segoe UI", 13, "bold"), command=self.open_samples)
        self.btn_samples.pack(side="top", pady=10, padx=20, fill="x")

        self.btn_upload = ctk.CTkButton(self.sidebar, text="📂 IMPORT DATA", height=45, fg_color="transparent", border_width=1, border_color="#00F5FF", font=("Segoe UI", 13, "bold"), command=self.upload_file)
        self.btn_upload.pack(side="top", pady=10, padx=20, fill="x")

        self.btn_export = ctk.CTkButton(self.sidebar, text="📥 EXPORT DATA", height=45, fg_color="#00F5FF", text_color="#000", font=("Segoe UI", 13, "bold"), command=self.export_file)
        self.btn_export.pack(side="top", pady=10, padx=20, fill="x")

        self.main_area = ctk.CTkFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=1, sticky="nsew", padx=30, pady=30)

        self.input_text = ctk.CTkTextbox(self.main_area, height=400, border_color="#333", border_width=1, font=("Consolas", 18), wrap="word")
        self.input_text.pack(fill="x", pady=10)
        self.input_text._textbox.bind("<Button-1>", self.on_text_click)
        
        # Add English and Arabic clipboard shortcuts explicitly
        self.input_text._textbox.bind("<<Paste>>", self.custom_paste)
        self.input_text._textbox.bind("<Control-c>", self.custom_copy)
        self.input_text._textbox.bind("<Control-v>", self.custom_paste)
        self.input_text._textbox.bind("<Control-x>", self.custom_cut)
        self.input_text._textbox.bind("<Control-a>", self.custom_select_all)
        
        # Handle Arabic layout (or any other layout) via generic KeyPress
        self.input_text._textbox.bind("<KeyPress>", self.handle_arabic_shortcuts)

        self.actions_frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        self.actions_frame.pack(fill="x", pady=10)

        self.btn_audit = ctk.CTkButton(self.actions_frame, text="🚀 START AUDIT", height=60, font=("Segoe UI", 16, "bold"), fg_color="#00F5FF", text_color="#000", command=self.run_audit)
        self.btn_audit.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.btn_auto_ling = ctk.CTkButton(self.actions_frame, text="✨ AUTO-FIX LINGUISTIC", height=60, font=("Segoe UI", 16, "bold"), fg_color="#FF00FF", hover_color="#C200C2", text_color="#000", command=self.auto_fix_linguistic)
        self.btn_auto_ling.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.btn_reset = ctk.CTkButton(self.actions_frame, text="🧹 RESET SESSION", height=60, font=("Segoe UI", 16, "bold"), fg_color="#FF5722", hover_color="#E64A19", text_color="#000", command=self.reset_session)
        self.btn_reset.pack(side="left", fill="x", expand=True)

        self.console = ctk.CTkTextbox(self.main_area, height=180, fg_color="#050505", font=("Consolas", 14), text_color="#00F5FF", wrap="word", state="disabled")
        self.console.pack(fill="both", expand=True, pady=10)

        self.all_issues = []

    def custom_copy(self, event=None):
        try:
            self.clipboard_clear()
            text = self.input_text._textbox.get("sel.first", "sel.last")
            self.clipboard_append(text)
            return "break"
        except Exception:
            return "break"

    def custom_cut(self, event=None):
        try:
            self.custom_copy()
            self.input_text._textbox.delete("sel.first", "sel.last")
            return "break"
        except Exception:
            return "break"

    def custom_select_all(self, event=None):
        try:
            self.input_text._textbox.tag_add("sel", "1.0", "end")
            return "break"
        except Exception:
            return "break"

    def custom_paste(self, event=None):
        try:
            text = self.clipboard_get()
            try:
                self.input_text._textbox.delete("sel.first", "sel.last")
            except:
                pass
            self.input_text.insert("insert", text)
            return "break"
        except Exception:
            return "break"

    def handle_arabic_shortcuts(self, event):
        # 4 represents the Control key mask in Tkinter state on Windows
        if event.state & 4:
            # Check physical keycodes: C=67, V=86, X=88, A=65
            # Also check event.char for the Arabic letters just in case
            char = getattr(event, 'char', '')
            if event.keycode == 67 or char == 'ؤ':
                return self.custom_copy()
            elif event.keycode == 86 or char == 'ر':
                return self.custom_paste()
            elif event.keycode == 88 or char == 'ء':
                return self.custom_cut()
            elif event.keycode == 65 or char == 'ش':
                return self.custom_select_all()

    def open_about(self):
        AboutUsWindow(self)

    def open_samples(self):
        SamplesWindow(self, self.insert_sample)

    def insert_sample(self, text):
        self.input_text.delete("1.0", "end")
        self.input_text.insert("1.0", text)
        self.log(f"[SYSTEM] Comprehensive sample loaded successfully.")

    def log(self, m):
        self.console.configure(state="normal")
        self.console.insert("end", m + "\n")
        self.console.configure(state="disabled")
        self.console.see("end")

    def run_audit(self):
        text = self.input_text.get("1.0", "end-1c")
        if not text.strip(): return
        
        if not self.original_text:
            self.original_text = text

        self.console.configure(state="normal")
        self.console.delete("1.0", "end")
        self.console.configure(state="disabled")
        self.log(">>> INITIALIZING ENGINE...")
        
        for data in self.theme_map.values():
            self.input_text._textbox.tag_remove(data["tag"], "1.0", "end")

        handlers = []
        if self.check_vars["Security"].get(): handlers.append(SecurityHandler())
        if self.check_vars["Tone"].get(): handlers.append(ToneHandler())
        if self.check_vars["Tech"].get(): handlers.append(TechHandler())
        if self.check_vars["Linguistic"].get(): handlers.append(LinguisticHandler(self.ai_spellchecker))

        if not handlers: return
        for i in range(len(handlers) - 1): handlers[i].set_next(handlers[i+1])
        
        raw_issues = handlers[0].handle(text, self.log)
        
        self.all_issues = []
        protected_ranges = [(iss.start, iss.end) for iss in raw_issues if iss.category != "grammar"]
        for iss in raw_issues:
            if iss.category == "grammar":
                if any(st <= iss.start < en for st, en in protected_ranges):
                    continue
            self.all_issues.append(iss)

        self.apply_visual_tags(text)

    def export_file(self):
        current_text = self.input_text.get("1.0", "end-1c").strip()
        if not current_text:
            messagebox.showwarning("Export", "Nothing to export!")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(current_text)
            messagebox.showinfo("Success", "Document exported successfully!")

    def upload_file(self):
        p = filedialog.askopenfilename(filetypes=[("Documents", "*.txt *.pdf")])
        if not p: return
        try:
            if p.endswith('.pdf'):
                with open(p, 'rb') as f: txt = "".join([pg.extract_text() for pg in PyPDF2.PdfReader(f).pages])
            else:
                with open(p, 'r', encoding='utf-8') as f: txt = f.read()
            self.original_text = txt
            self.ignored_memory.clear()
            self.input_text.delete("1.0", "end")
            self.input_text.insert("1.0", txt)
            self.run_audit()
        except Exception as e: messagebox.showerror("Error", str(e))

    def reset_session(self):
        if messagebox.askyesno("Reset", "Clear everything and reset memory?"):
            self.input_text.delete("1.0", "end")
            self.original_text = ""
            self.console.configure(state="normal")
            self.console.delete("1.0", "end")
            self.console.configure(state="disabled")
            self.ignored_memory.clear()
            self.all_issues = []
            self.log("[SYSTEM] Session reset.")

    def auto_fix_linguistic(self):
        text = self.input_text.get("1.0", "end-1c")
        active_ling_issues = [iss for iss in self.all_issues if iss.category == "grammar" and self.get_context_hash(text, iss) not in self.ignored_memory]

        if not active_ling_issues:
            messagebox.showinfo("Auto-Fix", "No linguistic errors to fix.")
            return

        preview_list = "\n".join([f"• {iss.matched_text} ➔ {iss.fix}" for iss in active_ling_issues[:15]])
        if messagebox.askyesno("Confirm Auto-Fix", f"Apply {len(active_ling_issues)} corrections?\n\n{preview_list}"):
            sorted_issues = sorted(active_ling_issues, key=lambda x: x.start, reverse=True)
            for iss in sorted_issues:
                current_text = self.input_text.get("1.0", "end-1c")
                s = self.get_tk_idx(current_text, iss.start)
                e = self.get_tk_idx(current_text, iss.end)
                self.input_text.delete(s, e)
                self.input_text.insert(s, iss.fix)
            self.run_audit()

    def get_context_hash(self, text, issue):
        return hash(f"{issue.category}:{issue.matched_text}")

    def apply_visual_tags(self, text):
        for data in self.theme_map.values():
            if data["tag"] in ["security", "tone"]:
                self.input_text._textbox.tag_config(data["tag"], background=data["color"], foreground="#000", underline=True)
            else:
                self.input_text._textbox.tag_config(data["tag"], foreground=data["color"], underline=True)

        visible_count = 0
        for issue in self.all_issues:
            if self.get_context_hash(text, issue) in self.ignored_memory: continue
            s = self.get_tk_idx(text, issue.start)
            e = self.get_tk_idx(text, issue.end)
            self.input_text._textbox.tag_add(issue.category, s, e)
            visible_count += 1
        self.log(f"\n[DONE] {visible_count} issues found.")

    def get_tk_idx(self, text, char_idx):
        line = text.count('\n', 0, char_idx) + 1
        col = char_idx - text.rfind('\n', 0, char_idx) - 1
        return f"{line}.{col}"

    def on_text_click(self, event):
        raw_idx = self.input_text._textbox.index(f"@{event.x},{event.y}")
        line, col = map(int, raw_idx.split('.'))
        text = self.input_text.get("1.0", "end-1c")
        abs_idx = sum(len(l) + 1 for l in text.split('\n')[:line-1]) + col
        
        clicked_issues = []
        for issue in self.all_issues:
            if self.get_context_hash(text, issue) in self.ignored_memory: continue
            if issue.start <= abs_idx <= issue.end:
                clicked_issues.append(issue)
        
        if clicked_issues:
            clicked_issues.sort(key=lambda x: x.end - x.start)
            target_issue = clicked_issues[0]
            color = self.theme_map[[k for k, v in self.theme_map.items() if v["tag"] == target_issue.category][0]]["color"]
            ActionPopup(self, target_issue, self.fix_issue, self.ignore_issue, color)

    def fix_issue(self, issue):
        text = self.input_text.get("1.0", "end-1c")
        s = self.get_tk_idx(text, issue.start)
        e = self.get_tk_idx(text, issue.end)
        self.input_text.delete(s, e)
        self.input_text.insert(s, issue.fix)
        self.run_audit()

    def ignore_issue(self, issue):
        self.ignored_memory.add(self.get_context_hash(self.input_text.get("1.0", "end-1c"), issue))
        self.run_audit()
