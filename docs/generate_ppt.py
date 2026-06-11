from pptx import Presentation
from pptx.util import Inches, Pt

def create_presentation():
    prs = Presentation()

    # Slide 1: Title Slide
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Smart Asset Management & Resource Allocation"
    subtitle.text = "A Data-Driven Approach to Organizing Shared Resources\n\nCult Open Projects 2026"

    # Slide 2: The Problem
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "The Challenge"
    tf = slide.placeholders[1].text_frame
    tf.text = "The Cultural Council manages a large pool of shared assets (Cameras, Audio, Props)."
    p = tf.add_paragraph()
    p.text = "Current Issues:"
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Reliance on manual registers and fragmented spreadsheets."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "High frequency of scheduling conflicts and delayed returns."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "No visibility into asset utilization or future demand."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "The Result: Operational inefficiency and underutilized resources."
    p.level = 0

    # Slide 3: The Solution
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Smart Asset Management Platform"
    tf = slide.placeholders[1].text_frame
    tf.text = "A centralized, full-stack digital platform for inventory and booking."
    p = tf.add_paragraph()
    p.text = "Key Capabilities:"
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Real-time inventory tracking."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Automated asset booking and approval workflows."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Role-based access control (Admin vs. Consumer)."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Built-in AI/ML Demand Forecasting."
    p.level = 1

    # Slide 4: System Architecture
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Technical Architecture"
    tf = slide.placeholders[1].text_frame
    tf.text = "Frontend: High-performance Vanilla JavaScript with Glassmorphism UI."
    p = tf.add_paragraph()
    p.text = "Backend API: Built on Python's FastAPI for high speed."
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Database: SQLite mapped using SQLAlchemy for persistence."
    p.level = 0
    p = tf.add_paragraph()
    p.text = "AI/ML Integration: scikit-learn model for predictive analytics."
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Deployment: Fully containerized using Docker & Docker Compose."
    p.level = 0

    # Slide 5: Database & Entities
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Database Schema (ERD)"
    tf = slide.placeholders[1].text_frame
    tf.text = "Users Table: Handles authentication, hashed passwords, and roles."
    p = tf.add_paragraph()
    p.text = "Assets Table: Tracks asset name, category, total quantity, and status."
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Bookings Table: Tracks who booked what, duration, and status (Pending, Approved, Returned)."
    p.level = 0

    # Slide 6: Key Features & Workflows
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Core Workflows"
    tf = slide.placeholders[1].text_frame
    tf.text = "Discovery: Users can browse the available inventory in real-time."
    p = tf.add_paragraph()
    p.text = "Booking: Users request an asset for a specific time period."
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Approval: Admins receive requests and can securely Approve or Reject them."
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Return Tracking: Admins mark assets as returned to restock inventory."
    p.level = 0

    # Slide 7: AI/ML Integration
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "AI Demand Forecasting"
    tf = slide.placeholders[1].text_frame
    tf.text = "The Goal: Prevent bottlenecks by predicting which assets will be requested."
    p = tf.add_paragraph()
    p.text = "The Model: A Random Forest Regressor trained on 2 years of synthetic historical data."
    p.level = 0
    p = tf.add_paragraph()
    p.text = "How it Works:"
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Factors in seasonality, weekends, and historical trends."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Provides live predictions directly to the Admin dashboard."
    p.level = 1

    # Slide 8: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Conclusion & Impact"
    tf = slide.placeholders[1].text_frame
    tf.text = "Impact:"
    p = tf.add_paragraph()
    p.text = "Eliminates scheduling conflicts."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Saves hours of administrative overhead."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Proactive management through AI insights."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Next Steps:"
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Scale to handle QR code-based asset scanning."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Integrate automated email reminders for overdue returns."
    p.level = 1

    prs.save("Presentation.pptx")

if __name__ == "__main__":
    create_presentation()
    print("Presentation saved as Presentation.pptx")
