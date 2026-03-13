// Copyright (c) 2024, Anansi and contributors
// For license information, please see license.txt

frappe.ui.form.on('Item', {
	refresh: function(frm) {
		// Show "View Prescriptions" button only for medicines
		if (frm.doc.is_medicine) {
			frm.add_custom_button(__('View Prescriptions'), function() {
				frappe.route_options = {
					"medicines.medicine": frm.doc.name
				};
				frappe.set_route("List", "Prescription");
			}, __('Pharma Management'));
		}
		
		// Add medicine-specific fields visibility
		if (frm.doc.is_medicine) {
			frm.set_df_property('salt_composition', 'hidden', 0);
			frm.set_df_property('dosage_form', 'hidden', 0);
			frm.set_df_property('expiry_date', 'hidden', 0);
			frm.set_df_property('manufacturer', 'hidden', 0);
		} else {
			frm.set_df_property('salt_composition', 'hidden', 1);
			frm.set_df_property('dosage_form', 'hidden', 1);
			frm.set_df_property('expiry_date', 'hidden', 1);
			frm.set_df_property('manufacturer', 'hidden', 1);
		}
	},
	
	is_medicine: function(frm) {
		// Toggle visibility of medicine-specific fields
		if (frm.doc.is_medicine) {
			frm.set_df_property('salt_composition', 'hidden', 0);
			frm.set_df_property('dosage_form', 'hidden', 0);
			frm.set_df_property('expiry_date', 'hidden', 0);
			frm.set_df_property('manufacturer', 'hidden', 0);
		} else {
			frm.set_df_property('salt_composition', 'hidden', 1);
			frm.set_df_property('dosage_form', 'hidden', 1);
			frm.set_df_property('expiry_date', 'hidden', 1);
			frm.set_df_property('manufacturer', 'hidden', 1);
			
			// Clear medicine-specific fields when unchecked
			frm.set_value('salt_composition', '');
			frm.set_value('dosage_form', '');
			frm.set_value('expiry_date', '');
			frm.set_value('manufacturer', '');
		}
	}
});
