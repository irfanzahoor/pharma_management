# -*- coding: utf-8 -*-
# Copyright (c) 2024, Anansi and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe import _


def after_install():
	"""Run after installation of the app"""
	setup_custom_fields()
	setup_workspace()
	setup_user_roles()
	frappe.db.commit()


def setup_custom_fields():
	"""Install custom fields for Item doctype"""
	custom_fields = [
		{
			"doctype": "Custom Field",
			"fieldname": "is_medicine",
			"label": "Is Medicine",
			"fieldtype": "Check",
			"insert_after": "item_group",
			"dt": "Item",
			"description": "Check if this item is a medicine"
		},
		{
			"doctype": "Custom Field",
			"fieldname": "salt_composition",
			"label": "Salt Composition",
			"fieldtype": "Data",
			"insert_after": "is_medicine",
			"dt": "Item",
			"depends_on": "is_medicine",
			"description": "Active salt composition of the medicine"
		},
		{
			"doctype": "Custom Field",
			"fieldname": "dosage_form",
			"label": "Dosage Form",
			"fieldtype": "Select",
			"insert_after": "salt_composition",
			"dt": "Item",
			"depends_on": "is_medicine",
			"options": "Tablet\nSyrup\nInjection\nCapsule\nOintment\nDrops\nPowder",
			"description": "Form of the medicine dosage"
		},
		{
			"doctype": "Custom Field",
			"fieldname": "expiry_date",
			"label": "Expiry Date",
			"fieldtype": "Date",
			"insert_after": "dosage_form",
			"dt": "Item",
			"depends_on": "is_medicine",
			"description": "Expiry date of the medicine"
		},
		{
			"doctype": "Custom Field",
			"fieldname": "manufacturer",
			"label": "Manufacturer",
			"fieldtype": "Link",
			"insert_after": "expiry_date",
			"dt": "Item",
			"depends_on": "is_medicine",
			"options": "Supplier",
			"description": "Manufacturer of the medicine"
		}
	]
	
	for field in custom_fields:
		if not frappe.db.exists("Custom Field", {"dt": field["dt"], "fieldname": field["fieldname"]}):
			frappe.get_doc(field).insert()


def setup_workspace():
	"""Create Pharma Management workspace"""
	if not frappe.db.exists("Workspace", "Pharma Management"):
		workspace = frappe.get_doc({
			"doctype": "Workspace",
			"title": "Pharma Management",
			"module": "Pharma Management",
			"shortcuts": [
				{
					"doctype": "Workspace Shortcut",
					"type": "DocType",
					"name": "Item",
					"label": "Medicines",
					"icon": "pill",
					"description": "Manage medicines and their properties",
					"filters": [
						{
							"doctype": "Workspace Shortcut Filter",
							"fieldname": "is_medicine",
							"condition": "=",
							"value": "1"
						}
					]
				},
				{
					"doctype": "Workspace Shortcut",
					"type": "DocType",
					"name": "Doctor",
					"label": "Doctors",
					"icon": "user-md",
					"description": "Manage doctor information and specializations"
				},
				{
					"doctype": "Workspace Shortcut",
					"type": "DocType",
					"name": "Prescription",
					"label": "Prescriptions",
					"icon": "file-medical",
					"description": "Manage patient prescriptions"
				},
				{
					"doctype": "Workspace Shortcut",
					"type": "DocType",
					"name": "Pharma Batch",
					"label": "Pharma Batches",
					"icon": "boxes",
					"description": "Track medicine batches and expiry dates"
				},
				{
					"doctype": "Workspace Shortcut",
					"type": "DocType",
					"name": "Pharma Sale",
					"label": "Pharma Sales",
					"icon": "shopping-cart",
					"description": "Track pharmacy sales and invoices"
				}
			]
		})
		workspace.insert()


def setup_user_roles():
	"""Create Pharma Manager role if it doesn't exist"""
	if not frappe.db.exists("Role", "Pharma Manager"):
		role = frappe.get_doc({
			"doctype": "Role",
			"role_name": "Pharma Manager",
			"desk_access": 1,
			"is_custom": 1
		})
		role.insert()
