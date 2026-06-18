class IncidentResponder:
    def __init__(self): self.runbooks = {}
    def register(self, alert_type, steps): self.runbooks[alert_type] = steps
    def handle(self, alert):
        steps = self.runbooks.get(alert["type"], [])
        if steps: return {"status": "resolved", "steps": [self.exec(s) for s in steps]}
        return {"status": "escalated"}
    def exec(self, step): return {"step": step, "done": True}
