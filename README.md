# Anansi Pharma Management

A comprehensive pharmacy management module for ERPNext that extends existing ERPNext functionality for pharmaceutical workflows.

## Features

### Medicine Management
- **Custom Fields for Items**: Extends the core Item doctype with medicine-specific fields:
  - `is_medicine` (Check): Identifies if an item is a medicine
  - `salt_composition` (Data): Active salt composition
  - `dosage_form` (Select): Tablet, Syrup, Injection, Capsule, etc.
  - `expiry_date` (Date): Medicine expiry date
  - `manufacturer` (Link → Supplier): Medicine manufacturer

### Core Doctypes
1. **Doctor**: Manage doctor information with specialization and contact details
2. **Prescription**: Link patients (Customers) to doctors with medicine details
3. **Pharma Batch**: Track medicine batches with manufacturing and expiry dates
4. **Pharma Sale**: Link sales invoices to prescriptions and customers

### Workspace Integration
- **Pharma Management Workspace**: Centralized dashboard with shortcuts to:
  - Medicines (filtered Items where is_medicine = 1)
  - Doctors
  - Prescriptions
  - Pharma Batches
  - Pharma Sales

### JavaScript Enhancements
- **Item Form Enhancement**: "View Prescriptions" button appears when `is_medicine = 1`
- **Dynamic Field Visibility**: Medicine-specific fields show/hide based on medicine checkbox
- **Prescription Filtering**: Direct navigation to prescriptions filtered by selected medicine

## Installation

1. **Install the App**:
   ```bash
   cd /path/to/your/bench
   bench get-app anansi_pharma_management
   bench install-app anansi_pharma_management
   ```

2. **Run Migrations**:
   ```bash
   bench migrate
   ```

3. **Restart Services**:
   ```bash
   bench restart
   ```

## Usage

### Complete Pharma Workflow

1. **Supplier Setup**: Create suppliers for medicine manufacturers
2. **Medicine Creation**: 
   - Create Items and mark `is_medicine = 1`
   - Fill in salt composition, dosage form, manufacturer
3. **Purchase Flow**:
   - Create Purchase Invoice for medicines
   - Create Pharma Batch with batch number, mfg date, expiry date
   - Create Stock Entry to move medicines to warehouse
4. **Prescription Flow**:
   - Create Doctor records
   - Create Prescription linking patient (Customer) and doctor
   - Add medicines with dosage, days, quantity
5. **Sales Flow**:
   - Create Sales Invoice for prescribed medicines
   - Create Pharma Sale linking invoice, prescription, and customer
6. **Returns**: Handle medicine returns through standard ERPNext return process

### Key Features

- **Batch Tracking**: Track medicine batches with expiry date warnings
- **Prescription Management**: Complete prescription workflow from doctor to patient
- **Integration**: Seamless integration with ERPNext's Stock, Buying, and Selling modules
- **Validation**: Automatic validation of medicine-specific fields
- **Reporting**: Built-in charts for medicine sales trends and expiring medicines

## Technical Details

### Custom Fields Added to Item Doctype
- All fields are conditional on `is_medicine = 1`
- Automatic validation ensures required fields are filled
- Manufacturer field links to Supplier doctype

### Doctype Relationships
- **Prescription** → **Customer** (Patient)
- **Prescription** → **Doctor**
- **Prescription Medicine** → **Item** (Medicine)
- **Pharma Batch** → **Item** (Medicine)
- **Pharma Sale** → **Sales Invoice**
- **Pharma Sale** → **Prescription**
- **Pharma Sale** → **Customer**

### Permissions
- System Manager: Full access to all doctypes
- Pharma Manager: Full access to pharma-specific doctypes
- Custom role created for pharmacy staff

## Development

### File Structure
```
anansi_pharma_management/
├── anansi_pharma_management/
│   ├── pharma_management/
│   │   ├── doctype/
│   │   │   ├── doctor/
│   │   │   ├── prescription/
│   │   │   ├── prescription_medicine/
│   │   │   ├── pharma_batch/
│   │   │   ├── pharma_sale/
│   │   │   └── pharma_management/
│   │   ├── custom_field.json
│   │   └── workspace.json
│   ├── public/js/
│   │   └── item.js
│   ├── utils/
│   │   └── item.py
│   ├── setup/
│   │   └── __init__.py
│   ├── hooks.py
│   ├── modules.txt
│   └── data.py
├── setup.py
├── requirements.txt
└── README.md
```

### Customization
- Modify `custom_field.json` to add more medicine-specific fields
- Update `workspace.json` to customize the Pharma Management workspace
- Extend `item.js` for additional Item form customizations
- Add validation logic in `utils/item.py`

## Support

For support and customization requests, please contact the development team.

## License

MIT License - See LICENSE file for details.

# pharma_management
