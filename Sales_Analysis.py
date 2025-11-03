import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Dashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Sales Analysis Dashboard")
        self.root.geometry("900x700")
        self.root.config(bg="#e2dedf")

        self.months = []
        self.sales_revenue = []
        self.product_quantities = []
        self.product_categories = ['Electronics', 'Clothing', 'Home Decor', 'Groceries', 'Books']
        self.category_sales = []
        self.regions = ['North', 'South', 'East', 'West']
        self.region_sales = []
        self.customer_age_groups = {}
        self.current_plot = 0
        self.fig = None
        self.canvas = None

        title_label = tk.Label(
            root,
            text="Sales Analysis Dashboard",
            font=("Arial", 20, "bold"),
            bg="#f4f4f4",
            fg="#333"
        )
        title_label.pack(pady=22)

        input_frame = tk.Frame(root, bg="#f4f4f4")
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Enter number of months (1-12):", font=("Arial", 12), bg="#f4f4f4").grid(row=0, column=0, padx=10, pady=10)
        self.entry_months = tk.Entry(input_frame, font=("Arial", 13), width=10)
        self.entry_months.grid(row=0, column=1, padx=10, pady=10)

        self.generate_button = tk.Button(root, text="Generate Dashboard",
                                         command=self.generate_data,
                                         bg="#9B67C5", fg="white",
                                         font=("Arial", 14, "bold"),
                                         padx=15, pady=8)
        self.generate_button.pack(pady=10)

        self.chart_frame = tk.Frame(root, bg="white", relief="solid", bd=1)
        self.chart_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.next_button = tk.Button(root, text="Next →", command=self.next_plot,
                             bg="skyblue", fg="white",
                             font=("Arial", 12, "bold"), state="disabled")
        self.next_button.pack(pady=10)

    def generate_data(self):
        try:
            months_count = int(self.entry_months.get())
            if months_count <= 0 or months_count > 12:
                messagebox.showerror("Invalid Input", "Months should be between 1 and 12")
                return

            np.random.seed(42)
            all_months = np.array(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
            self.months = all_months[:months_count]
            self.sales_revenue = np.random.randint(40000, 120000, size=months_count)
            self.product_quantities = np.random.randint(200, 1000, size=months_count)
            self.category_sales = np.random.randint(20000, 80000, size=len(self.product_categories))
            self.region_sales = np.random.randint(30000, 100000, size=len(self.regions))
            self.customer_age_groups = {
                '18-25': np.random.randint(100, 300),
                '26-35': np.random.randint(200, 400),
                '36-50': np.random.randint(150, 350),
                '50+': np.random.randint(50, 150)
            }

            self.current_plot = 0
            self.next_button.config(state="normal")
            self.show_plot()

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number for months.")

    def next_plot(self):
        self.current_plot += 1
        if self.current_plot > 4:
            self.current_plot = 0
        self.show_plot()

    def show_plot(self):
        if self.fig:
            plt.close(self.fig)
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        self.fig, ax = plt.subplots(figsize=(7, 5), dpi=100)

        if self.current_plot == 0:
            ax.plot(self.months, self.sales_revenue, marker='o', color='grey', linewidth=2)
            ax.set_title("Monthly Sales Revenue", fontsize=14)
            ax.set_xlabel("Months")
            ax.set_ylabel("Revenue (₹)")
            ax.grid(True)
        elif self.current_plot == 1:
            ax.bar(self.product_categories, self.category_sales, color="#8ABABB", edgecolor='black')
            ax.set_title("Sales by Product Category", fontsize=14)
            ax.set_ylabel("Sales (₹)")
            ax.set_xlabel("Categories")
        elif self.current_plot == 2:
            ax.fill_between(self.months, self.product_quantities, color="grey", alpha=0.6)
            ax.plot(self.months, self.product_quantities, color='grey', linewidth=2)
            ax.set_title("Product Quantities Sold", fontsize=14)
            ax.set_xlabel("Months")
            ax.set_ylabel("Quantity Sold")
        elif self.current_plot == 3:
            ax.bar(self.regions, self.region_sales, color="#C183A4", edgecolor='black')
            ax.set_title("Sales by Region", fontsize=14)
            ax.set_ylabel("Sales (₹)")
            ax.set_xlabel("Regions")
        elif self.current_plot == 4:
            ax.pie(self.customer_age_groups.values(),
                   labels=self.customer_age_groups.keys(),
                   autopct='%1.1f%%',
                   startangle=90,
                   colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99'])
            ax.set_title("Customer Age Demographics", fontsize=14)

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.chart_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)


if __name__ == "__main__":
    root = tk.Tk()
    app = Dashboard(root)
    root.mainloop()
