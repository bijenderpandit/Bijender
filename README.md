# Inventory Management System

A comprehensive inventory management system built with Flask, SQLite, and modern web technologies. The system manages 25 racks with different types of spare parts, providing a complete solution for inventory tracking, reporting, and analytics.

## Features

### 🏗️ **25 Racks Management**
- Organized storage system with 25 different racks
- Each rack has specific capacity and location
- Different categories: Electrical, Mechanical, Hydraulic, Pneumatic, etc.

### 📦 **Spare Parts Management**
- Complete spare parts catalog with detailed information
- Part numbers, names, categories, manufacturers, suppliers
- Stock levels with min/max thresholds
- Unit pricing and total value calculations

### 🔄 **Transaction Management**
- Stock IN/OUT transactions
- Inventory adjustments
- Reference numbers and notes
- User tracking for all transactions

### 📊 **Dashboard & Analytics**
- Real-time statistics and overview
- Interactive charts and graphs
- Low stock alerts
- Rack utilization tracking
- Recent activity monitoring

### 📈 **Reports & Export**
- Inventory summary reports
- Transaction history
- Low stock reports
- Rack utilization analysis
- CSV export functionality

### 🔐 **User Authentication**
- Secure login/logout system
- User registration
- Role-based access control

## Technology Stack

- **Backend**: Python Flask with Blueprint architecture
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: Bootstrap 5, Chart.js, Font Awesome
- **Authentication**: Flask-Login
- **Styling**: Modern CSS with gradients and animations

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Download
```bash
# If using git
git clone <repository-url>
cd inventory-system

# Or download and extract the files
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Initialize Database
```bash
python init_db.py
```

This will create:
- 25 racks with different categories
- Sample spare parts in each rack
- Admin user (username: `admin`, password: `admin123`)
- Sample transactions

### Step 4: Run the Application
```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Usage

### Login
- Use the admin credentials: `admin` / `admin123`
- Or register a new user account

### Dashboard
- View overall statistics
- Monitor low stock alerts
- Check rack utilization
- Review recent transactions

### Managing Racks
- Navigate to "Racks" in the sidebar
- Add new racks with specific categories
- Edit rack information and capacity
- View rack utilization

### Managing Spare Parts
- Navigate to "Spare Parts" in the sidebar
- Add new parts with detailed information
- Set min/max stock levels
- Assign parts to specific racks

### Transactions
- Navigate to "Transactions" in the sidebar
- Record stock IN/OUT movements
- Make inventory adjustments
- Add reference numbers and notes

### Reports
- Navigate to "Reports" in the sidebar
- Generate various inventory reports
- Export data to CSV format
- View analytics and charts

## Database Schema

### Tables
1. **User** - User accounts and authentication
2. **Rack** - 25 racks with categories and capacities
3. **SparePart** - Spare parts with detailed information
4. **InventoryTransaction** - All stock movements and adjustments

### Key Relationships
- Each spare part belongs to one rack
- Each transaction is linked to a spare part and user
- Racks can contain multiple spare parts

## Rack Categories

The system includes 25 racks organized by categories:

1. **R001** - Electrical Components
2. **R002** - Mechanical Parts
3. **R003** - Hydraulic Systems
4. **R004** - Pneumatic Components
5. **R005** - Electronic Sensors
6. **R006** - Control Systems
7. **R007** - Motors & Drives
8. **R008** - Bearings & Bushings
9. **R009** - Fasteners & Hardware
10. **R010** - Seals & Gaskets
11. **R011** - Filters & Lubricants
12. **R012** - Pumps & Valves
13. **R013** - Belts & Chains
14. **R014** - Gears & Sprockets
15. **R015** - Springs & Shocks
16. **R016** - Cables & Connectors
17. **R017** - Switches & Relays
18. **R018** - Circuit Boards
19. **R019** - Display Units
20. **R020** - Power Supplies
21. **R021** - Safety Equipment
22. **R022** - Tools & Instruments
23. **R023** - Plumbing Fittings
24. **R024** - HVAC Components
25. **R025** - General Spares

## File Structure

```
inventory-system/
├── app.py                 # Main Flask application
├── models.py              # Database models
├── init_db.py             # Database initialization script
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── blueprints/           # Flask blueprints
│   ├── __init__.py
│   ├── auth.py           # Authentication routes
│   ├── inventory.py      # Inventory management routes
│   ├── dashboard.py      # Dashboard routes
│   └── reports.py        # Reports routes
└── templates/            # HTML templates
    ├── base.html         # Base template
    ├── index.html        # Landing page
    ├── auth/             # Authentication templates
    ├── dashboard/        # Dashboard templates
    ├── inventory/        # Inventory templates
    └── reports/          # Report templates
```

## Customization

### Adding New Rack Types
Edit the `init_db.py` file to add new rack categories or modify existing ones.

### Modifying Spare Part Categories
Update the sample data in `init_db.py` to include different part categories.

### Styling Changes
Modify the CSS in `templates/base.html` to customize the appearance.

## Security Features

- Password hashing using Werkzeug
- Session management with Flask-Login
- CSRF protection
- Input validation and sanitization

## Performance Features

- Efficient SQLite database queries
- Optimized database relationships
- Responsive web design
- Fast page loading with CDN resources

## Support

For issues or questions:
1. Check the console for error messages
2. Verify database initialization completed successfully
3. Ensure all dependencies are installed
4. Check that the application is running on the correct port

## License

This project is open source and available under the MIT License. 