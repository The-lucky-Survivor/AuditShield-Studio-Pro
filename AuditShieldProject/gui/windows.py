import customtkinter as ctk
import os
import webbrowser
from PIL import Image

class ActionPopup(ctk.CTkToplevel):
    def __init__(self, parent, issue, on_fix, on_ignore, theme_color):
        super().__init__(parent)
        self.title("Action Required")
        self.geometry("400x250")
        self.attributes("-topmost", True)
        self.configure(fg_color="#0A0D14")
        self.transient(parent)
        self.grab_set() 
        
        ctk.CTkLabel(self, text=issue.category.upper(), font=("Segoe UI", 12, "bold"), text_color=theme_color).pack(pady=(20, 0))
        ctk.CTkLabel(self, text=issue.message, font=("Segoe UI", 18, "bold")).pack(pady=10)
        ctk.CTkLabel(self, text=f"Value: '{issue.matched_text}'", font=("Consolas", 12), text_color="#777").pack()
        
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=25)

        if issue.category == "security":
            ctk.CTkButton(btn_frame, text="Confirm Security", fg_color=theme_color, text_color="#000", font=("Segoe UI", 13, "bold"),
                          command=lambda: [on_ignore(issue), self.destroy()]).pack(side="left", padx=10)
        elif issue.category in ["tech", "grammar"]:
            ctk.CTkButton(btn_frame, text=f"Fix to: {issue.fix}", fg_color=theme_color, text_color="#000", font=("Segoe UI", 13, "bold"),
                          command=lambda: [on_fix(issue), self.destroy()]).pack(side="left", padx=10)
            ctk.CTkButton(btn_frame, text="Ignore", fg_color="#222", command=lambda: [on_ignore(issue), self.destroy()]).pack(side="left", padx=10)
        else:
             ctk.CTkButton(btn_frame, text="Accept Tone", fg_color=theme_color, text_color="#000", font=("Segoe UI", 13, "bold"),
                          command=lambda: [on_ignore(issue), self.destroy()]).pack(side="left", padx=10)

class SamplesWindow(ctk.CTkToplevel):
    def __init__(self, parent, on_select):
        super().__init__(parent)
        self.title("Comprehensive Samples Hub")
        self.geometry("850x700")
        self.attributes("-topmost", True)
        self.configure(fg_color="#0A0D14")
        
        ctk.CTkLabel(self, text="CHOOSE A COMPREHENSIVE TEST SAMPLE", font=("Impact", 25), text_color="#00C853").pack(pady=20)
        
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)
        
        comprehensive_samples = [
            {
                "title": "Sample 1: System Audit - Project Alpha",
                "content": "- SYSTEM AUDIT - PROJECT ALPHA\nSECURITY NOTICE: Do not share your login password in the main chat. Your temporary access code is \"Dev_Pass_2026\". Report any leak to admin@auditshield.io.\nTEAM CONDUCT: We must stay professional. We hate to see stupid comments in our codebase. Maintaining a good tone is essential for this project.\nTECH STACK: Our team is migrathing the core logic to a fluter environment to handle jason data more efficiently. The yolov module is running on the latest build.\nACTION REQUIRED: I need to receive the final documentation at my office adress. Please check if your cmputr can run the latest build without any teh errors."
            },
            {
                "title": "Sample 2: Healthcare System Log",
                "content": "-HEALTHCARE SYSTEM LOG - v2.1\nPATIENT PRIVACY: All doctors must log in with their unique password. Do not send patient files to doctor_x@hospital.org without encryption.\nSYSTEM STATUS: We are currently processsing the patient jason files. The AI model used is yolov for X-ray analysis, but we found a bug in the fluter dashboard during the last update.\nERROR LOG: The server had an unexpexted shutdown. I suspect the previous intern was a bit stupid with the server config. We need to improv the security accurasy before next week.\nACTION: Please send the conffidential report to the manager's adress."
            },
            {
                "title": "Sample 3: Project Proposal - Autonomous Systems",
                "content": "- PROJECT PROPOSAL: AUTONOMOUS SYSTEMS\nINTRODUCTION: Our team is devloping an app using fluter framework. The main goal is to detect objects using the yolov algorthm. We use jason for data interchange between the app and the server.\nSECURITY: The admin password is stored in a hidden file. Contact lead_dev@uni-project.edu for access.\nTEAM NOTES: To be honest, I hate the old design, it was very badword and unprofessional. We need to be more serious about the final delivry.\nHARDWARE: Ensure your cmputr has enough GPU power for the traning phase. Any teh issues should be reported immedately."
            },
            {
                "title": "Sample 4: Memo - Infrastructure Migration",
                "content": "- MEMO: INFRASTRUCTURE MIGRATION\nSTRICT NOTICE: Your corporate password must be changed every 30 days. Never email your credentials to hr_support@global-corp.com.\nTECH UPDATE: We are migrating our jason database to a cloud fluter service. The yolov module is being integrated into our security cameras.\nFEEDBACK: Some of the comments in the last meeting were stupid. We must avoid such an idiot approach to problem-solving. Stay professional at all times.\nLOGISTICS: The office adress is updated on the website. Please check the documntation for any missspelling or technical teh mistakes before the board meeting."
            }
        ]
        
        for s in comprehensive_samples:
            btn = ctk.CTkButton(scroll, text=s["title"], font=("Segoe UI", 14, "bold"), anchor="w", height=60, 
                               fg_color="#161b22", hover_color="#2A2D35", border_width=1, border_color="#333",
                               command=lambda content=s["content"]: [on_select(content), self.destroy()])
            btn.pack(fill="x", pady=5, padx=10)

class AboutUsWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("About & Technical Documentation")
        self.geometry("1050x850")
        self.configure(fg_color="#0A0D14")
        self.attributes("-topmost", True)
        
        self.image_refs = []

        main_scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        main_scroll.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(main_scroll, text="AUDIT SHIELD STUDIO PRO", font=("Impact", 45), text_color="#00F5FF").pack(pady=(20, 20))
        
        imp_f = ctk.CTkFrame(main_scroll, fg_color="#111", border_width=1, border_color="#333", corner_radius=10)
        imp_f.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(imp_f, text="🚀 IMPORTANCE", font=("Segoe UI", 20, "bold"), text_color="#FF4444").pack(anchor="w", padx=20, pady=(15, 5))
        importance_text = (
            "AuditShield Studio Pro is a state-of-the-art, 100% on-device AI auditing engine. "
            "In today's digital landscape, protecting sensitive information is strictly paramount. "
            "Our tool ensures that your documents and source code remain completely confidential by proactively identifying and redacting security leaks "
            "such as exposed passwords and API keys."
        )
        ctk.CTkLabel(imp_f, text=importance_text, font=("Segoe UI", 15), wraplength=900, justify="left", text_color="#DDD").pack(padx=20, pady=(0, 15), anchor="w")

        guide_f = ctk.CTkFrame(main_scroll, fg_color="#111", border_width=1, border_color="#333", corner_radius=10)
        guide_f.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(guide_f, text="📖 OPERATIONAL GUIDE", font=("Segoe UI", 20, "bold"), text_color="#FFB700").pack(anchor="w", padx=20, pady=(15, 5))
        
        guide_text = (
            "1. 📂 Data Entry: Import files or paste text.\n"
            "2. ⚙️ System Setup: Toggle filters from the left panel.\n"
            "3. 🚀 Execution: Press 'START AUDIT'.\n"
            "4. 🖱️Interaction: Click highlighted text to fix issues.\n"
            "5. 📥 Delivery: Export sanitized results securely."
        )
        ctk.CTkLabel(guide_f, text=guide_text, font=("Segoe UI", 15), justify="left", text_color="#DDD").pack(padx=20, pady=(0, 15), anchor="w")

        ctk.CTkLabel(main_scroll, text="THE LUCKY SURVIVOR TEAM", font=("Impact", 30), text_color="#FF00FF").pack(pady=30)

        team = [
            ("Ibrahim Adel El-ashry", "GENERATIVE AI ENGINEER", 
             "Building AI Agents and data-driven solutions with a foundation in Cybersecurity.", 
             "unnamed (8).jpg", "#E64A19", "https://www.linkedin.com/in/ibrahem-elashry-aa6032307/", "https://github.com/Ibrahim2005507"),
            ("Seif El-dein Ayman", "MACHINE LEARNING ENGINEER", 
             "Expert in Computer Vision and YOLO-based object detection systems.", 
             "WhatsApp Image 2025-12-08 at 18.16.07_df99f53e.jpg", "#1976D2", "https://www.linkedin.com/in/seif-el-dein-ayman/", "https://github.com/Seif-Ayman1"),
            ("Abdallah El-Mallah", "SOFTWARE ENGINEER", 
             "Specializing in cross-platform development and system architecture.", 
             "unnamed (17).jpg", "#388E3C", "https://www.linkedin.com/in/abdallah-el-mallah/", "https://github.com/abdallah-XD"),
            ("Ahmed Ashraf", "DATA SCIENTIST", 
             "Passionate about EDA, statistical modeling, and data visualization.", 
             "WhatsApp Image 2025-12-08 at 18.14.55_395c6f7c.jpg", "#8E24AA", "https://www.linkedin.com/in/ahmed-ashraf-fawzy-fouad-ibrahim-issa-alhaitawi/", "https://github.com/ahmed-ashraf-fawzy-fouad-ibrahim-issa-5")
        ]

        script_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(script_dir)

        for name, role, bio, img_file, avatar_color, li, gh in team:
            card = ctk.CTkFrame(main_scroll, fg_color="#161b22", border_width=1, border_color="#333", corner_radius=12)
            card.pack(fill="x", padx=40, pady=10)
            
            img_path = os.path.join(parent_dir, img_file)
            
            try:
                if not os.path.exists(img_path):
                    raise FileNotFoundError
                
                with open(img_path, 'rb') as f:
                    pil_img = Image.open(f).convert("RGBA")
                    img = ctk.CTkImage(light_image=pil_img, size=(100, 100))
                    self.image_refs.append(img)
                ctk.CTkLabel(card, image=img, text="").pack(side="left", padx=20, pady=20)
                
            except Exception:
                first_letter = name[0].upper()
                avatar_frame = ctk.CTkFrame(card, width=100, height=100, corner_radius=50, fg_color=avatar_color)
                avatar_frame.pack(side="left", padx=20, pady=20)
                avatar_frame.pack_propagate(False)
                ctk.CTkLabel(avatar_frame, text=first_letter, font=("Segoe UI", 45, "bold"), text_color="#FFF").place(relx=0.5, rely=0.5, anchor="center")
                
            info_f = ctk.CTkFrame(card, fg_color="transparent")
            info_f.pack(side="left", fill="both", expand=True, pady=15)
            
            ctk.CTkLabel(info_f, text=name, font=("Segoe UI", 22, "bold"), text_color="#FFF").pack(anchor="w")
            ctk.CTkLabel(info_f, text=role, font=("Segoe UI", 13, "bold"), text_color="#00F5FF").pack(anchor="w", pady=(0, 5))
            ctk.CTkLabel(info_f, text=bio, font=("Segoe UI", 14), text_color="#BBB", wraplength=600, justify="left").pack(anchor="w", pady=(0, 10))
            
            btn_f = ctk.CTkFrame(info_f, fg_color="transparent")
            btn_f.pack(anchor="w")
            ctk.CTkButton(btn_f, text="LinkedIn", width=100, height=30, fg_color="#0077b5", font=("Segoe UI", 12, "bold"), command=lambda l=li: webbrowser.open(l)).pack(side="left", padx=(0, 10))
            ctk.CTkButton(btn_f, text="GitHub", width=100, height=30, fg_color="#333", font=("Segoe UI", 12, "bold"), command=lambda g=gh: webbrowser.open(g)).pack(side="left")
