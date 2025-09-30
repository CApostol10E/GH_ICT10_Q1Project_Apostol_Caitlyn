from pyscript import display, document

def ordering_form(e):
    try:
        # Customer info
        customer_name = document.getElementById('cust_name').value
        customer_phone = document.getElementById('cust_phone').value
        customer_email = document.getElementById('cust_email').value

        # Orders (blank treated as 0)
        item1 = float(document.getElementById('menu1').value or 0)
        item2 = float(document.getElementById('menu2').value or 0)
        item3 = float(document.getElementById('menu3').value or 0)
        item4 = float(document.getElementById('menu4').value or 0)
        item5 = float(document.getElementById('menu5').value or 0)
        item6 = float(document.getElementById('menu6').value or 0)

        # Total
        total = item1 + item2 + item3 + item4 + item5 + item6

        # Clear old output
        document.getElementById("output").innerHTML = ""

        # Show results
        display(f"Customer Name: {customer_name}", target="output")
        display(f"Phone: {customer_phone}", target="output")
        display(f"Email: {customer_email}", target="output")
        display(f"Total Payment: ₱{total:.2f}", target="output")
        display("✅ Your order has been checked and is ready to go!", target="output")

    except Exception as ex:
        display(f"Error: {ex}", target="output")
