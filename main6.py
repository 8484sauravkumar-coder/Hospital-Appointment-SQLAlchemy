
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Database connection
engine = create_engine("sqlite:///hospital.db")

Base = declarative_base()

# Appointment table
class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True)
    patient = Column(String(100))
    doctor = Column(String(100))
    date = Column(String(20))


# Create database table
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


# Book appointment
def book_appointment():
    patient = input("Enter patient name: ")
    doctor = input("Enter doctor name: ")
    date = input("Enter appointment date: ")

    appointment = Appointment(
        patient=patient,
        doctor=doctor,
        date=date
    )

    session.add(appointment)
    session.commit()

    print("\nAppointment booked successfully!")


# View appointments
def show_appointments():
    appointments = session.query(Appointment).all()

    print("\n--- Hospital Appointments ---")

    for appointment in appointments:
        print("ID:", appointment.id)
        print("Patient:", appointment.patient)
        print("Doctor:", appointment.doctor)
        print("Date:", appointment.date)
        print("----------------------")


# Main menu
while True:
    print("\n1. Book Appointment")
    print("2. View Appointments")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_appointment()

    elif choice == "2":
        show_appointments()

    elif choice == "3":
        session.close()
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
