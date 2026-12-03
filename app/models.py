from sqlalchemy import Column, Integer, String, Date, Numeric, DateTime
from sqlalchemy.sql import func
from app.database import Base


class Invoice(Base):

    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)

    invoice_number = Column(String(100), unique=True, nullable=False)

    vendor_name = Column(String(200), nullable=False)

    invoice_date = Column(Date, nullable=True)

    subtotal = Column(Numeric(12, 2), default=0)

    tax_amount = Column(Numeric(12, 2), default=0)

    total_amount = Column(Numeric(12, 2), default=0)

    created_at = Column(DateTime, server_default=func.now())