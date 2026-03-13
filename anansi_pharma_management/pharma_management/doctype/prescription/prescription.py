# -*- coding: utf-8 -*-
# Copyright (c) 2024, Anansi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Prescription(Document):
	def validate(self):
		self.calculate_total_amount()
	
	def calculate_total_amount(self):
		total = 0
		for medicine in self.medicines:
			total += medicine.amount or 0
		self.total_amount = total
