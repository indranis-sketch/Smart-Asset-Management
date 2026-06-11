# Smart Asset Management Platform
## Presentation Slides Content

*(Note: You can copy and paste this text directly into PowerPoint, Google Slides, or Canva to create your presentation!)*

---

### Slide 1: Title Slide
**Title:** Smart Asset Management & Resource Allocation
**Subtitle:** A Data-Driven Approach to Organizing Shared Resources
**Presenter:** [Your Name]
**Event:** Cult Open Projects 2026

---

### Slide 2: The Problem
**Title:** The Challenge
- The Cultural Council manages a large pool of shared assets (Cameras, Audio, Props).
- **Current Issues:**
  - Reliance on manual registers and fragmented spreadsheets.
  - High frequency of scheduling conflicts and delayed returns.
  - No visibility into asset utilization or future demand.
- **The Result:** Operational inefficiency and underutilized resources.

---

### Slide 3: The Solution
**Title:** Smart Asset Management Platform
- A centralized, full-stack digital platform for inventory and booking.
- **Key Capabilities:**
  - Real-time inventory tracking.
  - Automated asset booking and approval workflows.
  - Role-based access control (Admin vs. Consumer).
  - Built-in AI/ML Demand Forecasting.

---

### Slide 4: System Architecture
**Title:** Technical Architecture
- **Frontend:** High-performance Vanilla JavaScript with a modern Glassmorphism UI (HTML5/CSS3).
- **Backend API:** Built on Python's **FastAPI** for high speed and asynchronous requests.
- **Database:** SQLite mapped using SQLAlchemy for structured, relational data persistence.
- **AI/ML Integration:** Integrated **scikit-learn** model for predictive analytics.
- **Deployment:** Fully containerized using Docker & Docker Compose.

---

### Slide 5: Database & Entities
**Title:** Database Schema (ERD)
- **Users Table:** Handles authentication, hashed passwords (bcrypt), and roles.
- **Assets Table:** Tracks asset name, category, total quantity, and status.
- **Bookings Table:** The central relationship table tracking who booked what, the duration, and the approval status (Pending, Approved, Returned).

---

### Slide 6: Key Features & Workflows
**Title:** Core Workflows
- **Discovery:** Users can browse the available inventory in real-time.
- **Booking:** Users request an asset for a specific time period.
- **Approval:** Admins receive requests on their dashboard and can securely Approve or Reject them.
- **Return Tracking:** Admins mark assets as returned, releasing them back into the available pool automatically.

---

### Slide 7: AI/ML Integration
**Title:** AI Demand Forecasting
- **The Goal:** Prevent bottlenecks by predicting which assets will be heavily requested.
- **The Model:** A Random Forest Regressor trained on 2 years of synthetic historical data.
- **How it Works:** 
  - Factors in seasonality, weekends, and historical trends.
  - The Admin dashboard fetches live predictions daily, showing exactly how many requests to expect for each item.

---

### Slide 8: Conclusion & Next Steps
**Title:** Conclusion & Impact
- **Impact:**
  - Eliminates scheduling conflicts.
  - Saves hours of administrative overhead.
  - Proactive management through AI insights.
- **Next Steps:**
  - Scale to handle QR code-based asset scanning.
  - Integrate automated email reminders for overdue returns.
- **Thank You!**
