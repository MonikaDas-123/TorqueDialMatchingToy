import tkinter as tk

class TorqueDialMatchingToy(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Torque Dial Matching Toy [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.torque_val = tk.IntVar(value=10)
        self.target_torque = 45

        self._build_ui()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Torque Dial Matching Toy Lab", font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header, text="Set the assembly torque dial to match the specified target specification card.", font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, padx=20, pady=20)
        panel.pack(fill=tk.BOTH, expand=True)

        self.target_lbl = tk.Label(panel, text=f"Target Specification: {self.target_torque} Nm", font=("Segoe UI", 12, "bold"), fg="#2563EB", bg="white")
        self.target_lbl.pack(anchor="w", pady=(0, 20))

        slider_box = tk.Frame(panel, bg="#F8FAFC", relief=tk.SOLID, bd=1, padx=16, pady=16)
        slider_box.pack(fill=tk.X, pady=10)

        tk.Label(slider_box, text="Rotary Torque Setting (Nm):", font=("Segoe UI", 10, "bold"), fg="#475569", bg="#F8FAFC").pack(anchor="w", pady=(0, 6))
        tk.Scale(slider_box, from_=0, to=100, orient=tk.HORIZONTAL, variable=self.torque_val, command=lambda _: self._check_torque(), bg="#F8FAFC", font=("Segoe UI", 10)).pack(fill=tk.X)

        self.status_lbl = tk.Label(panel, text="Status: Adjust dial.", font=("Segoe UI", 10, "bold"), fg="#3B82F6", bg="white")
        self.status_lbl.pack(anchor="w", pady=(30, 0))

    def _check_torque(self):
        val = self.torque_val.get()
        if val == self.target_torque:
            self.status_lbl.config(text=f"Torque matched exactly at {val} Nm! Specification verified.", fg="#10B981")
        else:
            self.status_lbl.config(text=f"Current: {val} Nm | Target: {self.target_torque} Nm", fg="#EF4444")

if __name__ == "__main__":
    TorqueDialMatchingToy().mainloop()
