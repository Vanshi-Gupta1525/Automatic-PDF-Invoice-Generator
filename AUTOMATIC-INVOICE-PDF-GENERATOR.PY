import re
from fpdf import FPDF

# CUSTOMER PERSONAL DETAILS
class Invoicegenerator:
    def __init__(self):
        self.items = []
        self.sub_total = 0
        self.total_gst = 0
        self.grand_total = 0
        
        
    def customer(self):
        
        
        print("----Enter Customer Details----")
        
        while True:
            self.name = input("Enter Name:").strip()
            self.contact = input("Enter Contact:").strip()
            self.address = input("Enter Address:").strip()
            self.email = input("Enter Email Id: ").strip()
            
            # YAHA VALIDATE_ALL KO CALL KIYA GYA HAI
            
            if self.validate_all():
                break
            else:
                print("\n⚠️ Please enter valid customer details again!\n")
                       
        
# VALIDATION

    def validate_name(self):
        if not self.name:
            return "Name can't be Empty"
        
        # Space allow karne ke liye regex use kiya hai (e.g., "Vamshi Gupta")
        
        if not re.match(r"^[A-Za-z ]+$", self.name):
            return "Name should contain only alphabets and spaces"
        
        return None
    
    def validate_contact(self):
        if not self.contact.isdigit():
            return "Contact must contain numbers only"
        
        
        if len(self.contact) != 10:
            return "Contact must be exactly 10 digits"
        
        return None
    
    def validate_email(self):
        pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        if not re.match(pattern, self.email):
            return "Invalid email address"
        
        return None
    
    def validate_address(self):
        if not self.address or len(self.address) < 5:
            return "Address is too short or empty"
         
        return None
    
    def validate_all(self):
        errors = [
            self.validate_name(),
            self.validate_contact(),
            self.validate_address(),
            self.validate_email()
        ]
        errors = [error for error in errors if error]

        if errors:
            for error in errors:
                print("❌ Error:", error)
            return False
        return True

 
# --- PRODUCT DETAILS + VALIDATION ---
    def product(self):
        print("\n---- Enter Product Details ----")
        while True:
            # 1. Product Name Validation
            while True:
                self.product_name = input("Enter Product Name: ").strip()
                if self.product_name:
                    break
                print("❌ Error: Product name can't be empty!")

            # 2. Quantity Validation (must be > 0 number)
            while True:
                try:
                    self.quantity = float(input("Enter Quantity: "))
                    if self.quantity > 0:
                        break
                    print("❌ Error: Quantity must be greater than 0!")
                except ValueError:
                    print("❌ Error: Please enter a valid number for Quantity!")

            # 3. Price Validation (must be > 0 number)
            while True:
                try:
                    self.price = float(input("Enter Price: "))
                    if self.price > 0:
                        break
                    print("❌ Error: Price must be greater than 0!")
                except ValueError:
                    print("❌ Error: Please enter a valid number for Price!")

            # 4. GST Rate Validation (0 to 100%)
            while True:
                try:
                    self.gst = float(input("Enter GST Rate (%): "))
                    if 0 <= self.gst <= 100:
                        break
                    print("❌ Error: GST Rate must be between 0 and 100!")
                except ValueError:
                    print("❌ Error: Please enter a valid number for GST!")

            # Item Calculation
            item_sub_total = self.price * self.quantity
            item_gst = (item_sub_total * self.gst) / 100
            item_total = item_sub_total + item_gst

            item_details = {
                "product_name": self.product_name,
                "quantity": self.quantity,
                "price": self.price,
                "sub_total": item_sub_total,
                "gst": self.gst,
                "GST": item_gst,
                "total_amount": item_total
            }
            self.items.append(item_details)

            choice = input("Do you want to add more items? (Yes/No): ").strip().lower()
            if choice not in ['yes', 'y']:
                break

# CALCULATION 
    def calculation(self):
        self.sub_total = sum(item["sub_total"] for item in self.items)
        self.total_gst = sum(item["GST"] for item in self.items)
        self.grand_total = sum(item["total_amount"] for item in self.items)
       
        
    '''def show(self):
        print("-----Bill Information-----")
        print(f'Customer Name:{self.name}')
        print(f'Contact:{self.contact}')
        print(f'Address:{self.address}')
        print(f'Product Name:{self.product_name}')
        print(f'Quantity:{self.quantity}')
        print(f'Price per pcs:{self.price}')
        print(f'Sub-Total:{self.sub_total}')
        print(f'Apply {self.gst},% GST on {self.sub_total}, is {self.GST}')
        print(f'Total Amount :{self.total_amount}')'''
        
    def generate_pdf(self):
        
        if not self.items:
            print("❌ Error: No products added. PDF cannot be generated.")
            return
            
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        
        pdf.cell(200, 10, text="------Bill Information-----", ln=True, align='C')
        pdf.ln(10)
        
        pdf.cell(200, 10, text=f'Customer Name: {self.name}', ln=True)
        pdf.cell(200, 10, text=f'Contact: {self.contact}', ln=True)
        pdf.cell(200, 10, text=f'Addresse: {self.address}', ln=True)
        pdf.cell(200, 10, text=f'Email-Id: {self.email}', ln=True)
        pdf.ln(5)
        
        # ROUGH
        '''pdf.cell(200, 10, text=f'Product Name: {self.product_name}', ln=True)
        pdf.cell(200, 10, text=f'Quantity: {self.quantity}', ln=True)
        pdf.cell(200, 10, text=f'Price: {self.price}', ln=True)
        pdf.cell(200, 10, text=f'Sub-Total: {self.sub_total}', ln=True)
        pdf.cell(200, 10, text=f'GST ({self.gst}%): {self.GST}', ln=True)
        pdf.cell(200, 10, text=f'Total Amount: {self.total_amount}', ln=True) '''
        
        # TABLE HEADER
        pdf.set_font("Arial", style="B", size=10)
        column_widths = [50,20,25,25,25,25]
        headers = ["Product", "Quantity", "Price", "Sub-Total", "GST","Total-Amount"]
        
        for i, header in enumerate(headers):
            pdf.cell(column_widths[i], 8, header, border=1, align="C")
        pdf.ln()
        
        # Table Rows
        pdf.set_font("Arial", size=10, align="C")
        for item in self.items:
            pdf.cell(column_widths[0], 8, str(item["product_name"]), border=1)
            pdf.cell(column_widths[1], 8, str(item["quantity"]), border=1, align="C")
            pdf.cell(column_widths[2], 8, f"{item['price']:.2f}", border=1, align="R")
            pdf.cell(column_widths[3], 8, f"{item['sub_total']:.2f}", border=1, align="R")
            pdf.cell(column_widths[4], 8, f"{item['GST']:.2f}", border=1, align="R")
            pdf.cell(column_widths[5], 8, f"{item['total_amount']:.2f}", border=1, align="R")
            pdf.ln()

        pdf.ln(5)
        # Summary Totals
        pdf.set_font("Arial", style="B", size=11)
        pdf.cell(180, 10, text=f"Overall Sub-Total: {self.sub_total:.2f}", ln=True, align="R")
        pdf.cell(180, 10, text=f"Total GST: {self.total_gst:.2f}", ln=True, align="R")
        pdf.cell(180, 10, text=f"Grand Total: {self.grand_total:.2f}", ln=True, align="R")

        
        filename = f"Invoice_{self.name.replace(' ', '_')}.pdf"
        pdf.output(filename)
        print(f"\nSuccess! PDF Invoice saved as '{filename}'")
        

# --- RUN PROJECT ---
invoice = Invoicegenerator()
invoice.customer()
invoice.product()
invoice.calculation()
invoice.generate_pdf()





# VALIDATION COMPLETE HO GYA HAI AB ISME LOGO OR COMPANY KI DETAILS ADD KARNI HAI OT USKE BAAD GUI