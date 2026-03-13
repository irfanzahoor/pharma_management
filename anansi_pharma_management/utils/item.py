# -*- coding: utf-8 -*-
# Copyright (c) 2024, Anansi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


def validate_medicine_fields(doc, method):
	"""Validate medicine-specific fields when is_medicine is checked"""
	if doc.is_medicine:
		if not doc.salt_composition:
			frappe.throw("Salt Composition is required for medicines")
		
		if not doc.dosage_form:
			frappe.throw("Dosage Form is required for medicines")
		
		if not doc.manufacturer:
			frappe.throw("Manufacturer is required for medicines")
		
		# Validate that the manufacturer is a supplier
		if doc.manufacturer:
			supplier = frappe.get_doc("Supplier", doc.manufacturer)
			if supplier.supplier_group != "Pharmaceuticals":
				frappe.msgprint("Warning: This supplier is not in the Pharmaceuticals group", alert=True)
