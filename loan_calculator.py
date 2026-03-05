class LoanCalculator:
    def __init__(self, principal, annual_rate, years):
        self.principal = principal
        self.annual_rate = annual_rate
        self.years = years

    def calculate_monthly_payment(self):
        monthly_rate = self.annual_rate / 100 / 12
        number_of_payments = self.years * 12
        monthly_payment = (self.principal * monthly_rate) / (1 - (1 + monthly_rate) ** -number_of_payments)
        return monthly_payment

    def calculate_total_paid(self):
        return self.calculate_monthly_payment() * self.years * 12

    def calculate_total_interest(self):
        return self.calculate_total_paid() - self.principal

    def get_loan_summary(self):
        return f'Loan Summary:\n - Principal: ${self.principal}\n - Annual Rate: {self.annual_rate}%\n - Years: {self.years}\n - Monthly Payment: ${self.calculate_monthly_payment():.2f}\n - Total Paid: ${self.calculate_total_paid():.2f}\n - Total Interest: ${self.calculate_total_interest():.2f}'

def main():
    print('Welcome to the Loan Calculator!')
    principal = float(input('Enter the loan principal: '))
    annual_rate = float(input('Enter the annual interest rate (in %): '))
    years = int(input('Enter the number of years for the loan: '))

    calculator = LoanCalculator(principal, annual_rate, years)
    print(calculator.get_loan_summary())

if __name__ == '__main__':
    main()