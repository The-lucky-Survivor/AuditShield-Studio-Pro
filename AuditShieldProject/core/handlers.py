import re
from abc import ABC, abstractmethod
from .models import AuditIssue

class ContentHandler(ABC):
    def __init__(self):
        self._next_handler = None

    def set_next(self, handler):
        self._next_handler = handler
        return handler

    @abstractmethod
    def handle(self, text, log_callback):
        if self._next_handler:
            return self._next_handler.handle(text, log_callback)
        return []

class SecurityHandler(ContentHandler):
    def handle(self, text, log_callback):
        log_callback("[SEC] Analyzing security leaks...")
        issues = []
        for match in re.finditer(r'[\w\.-]+@[\w\.-]+', text):
            issues.append(AuditIssue(match.start(), match.end(), "Sensitive Email detected.", "[REDACT]", "security", match.group()))
        for match in re.finditer(r'(?i)\bpassword\b', text):
            issues.append(AuditIssue(match.start(), match.end(), "Credential exposure risk.", "****", "security", match.group()))
        return issues + super().handle(text, log_callback)

class ToneHandler(ContentHandler):
    def handle(self, text, log_callback):
        log_callback("[TONE] Analyzing professional language...")
        issues = []
        offensive = ["badword", "stupid", "idiot", "hate"]
        for word in offensive:
            for match in re.finditer(rf'(?i)\b{word}\b', text):
                issues.append(AuditIssue(match.start(), match.end(), "Unprofessional term.", "---", "tone", match.group()))
        return issues + super().handle(text, log_callback)

class TechHandler(ContentHandler):
    def handle(self, text, log_callback):
        log_callback("[TECH] Validating technical terms...")
        issues = []
        typos = {"fluter": "Flutter", "jason": "JSON", "yolov": "YOLO"}
        for wrong, right in typos.items():
            for match in re.finditer(rf'(?i)\b{wrong}\b', text):
                issues.append(AuditIssue(match.start(), match.end(), f"Technical Typo.", right, "tech", match.group()))
        return issues + super().handle(text, log_callback)

class LinguisticHandler(ContentHandler):
    def __init__(self, spell_instance):
        super().__init__()
        self.spell = spell_instance
        self.cache = {} 

    def handle(self, text, log_callback):
        log_callback("[LING] AI Spelling Audit active (Optimized)...")
        issues = []
        words_raw = re.findall(r"\b[a-zA-Z]+['-]?[a-zA-Z]*\b", text) 
        unique_words = set(words_raw)

        for word in unique_words:
            lower_word = word.lower()
            if lower_word not in self.cache:
                misspelled = self.spell.unknown([lower_word])
                if misspelled:
                    self.cache[lower_word] = self.spell.correction(lower_word)
                else:
                    self.cache[lower_word] = lower_word
            
            correction = self.cache[lower_word]
            if correction and correction != lower_word:
                for match in re.finditer(rf'(?i)\b{word}\b', text):
                    issues.append(AuditIssue(match.start(), match.end(), "Linguistic Error.", correction, "grammar", match.group()))
        
        return issues + super().handle(text, log_callback)
