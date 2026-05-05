class AuditIssue:
    def __init__(self, start, end, message, fix, category, matched_text=""):
        self.start = start
        self.end = end
        self.message = message
        self.fix = fix
        self.category = category
        self.matched_text = matched_text
