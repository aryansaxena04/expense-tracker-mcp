from fastmcp import FastMCP
from database import Base , SessionLocal ,engine
from sqlalchemy import Column, Integer, Float, String

mcp = FastMCP("expense-tracker")


class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    date=Column(String,nullable=False)
    details = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String, nullable=False)
    mode_payment = Column(String, nullable=False)

def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database created successfully")




@mcp.tool()
def add_expense(date,detail,amount,category,mode):
    db=SessionLocal()
    try:
        expense=Expense(
            date=date,
            details=detail,
            amount=amount,
            category=category,
            mode_payment=mode
        )
        db.add(expense)
        db.commit()
        db.refresh(expense)
        return f"expense is added successfully with id: {expense.id}"

    except:
        return f"error in adding expense"
    
    finally:
        db.close()

@mcp.tool
def list_expense(start_date:str,end_date):
    db=SessionLocal()
    try:
        expense=(
            db.query(Expense)
            .filter(
                Expense.date.between(start_date,end_date)
            )
            .all()
        )
        if not expense:
            return "No expense found"
        
        result=[]
        for expense in expense:
            result.append({
                "id":expense.id,
                "date": expense.date,
                "detail":expense.details,
                "amount":expense.amount,
                "category":expense.category,
                "mode of payment":expense.mode_payment
            })
        return result
    finally:
        db.close()

if __name__ == "__main__":
    init_db() #initialization of database 
    mcp.run(transport="http",host="0.0.0.0",port=8000)
