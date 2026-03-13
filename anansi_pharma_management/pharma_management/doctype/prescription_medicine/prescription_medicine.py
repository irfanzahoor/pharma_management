# -*- coding: utf-8 -*-
# Copyright (c) 2024, Anansi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class PrescriptionMedicine(Document):
	def validate(self):
		self.calculate_amount()
	
	def calculate_amount(self):
		if self.rate and self.quantity:
			self.amount = self.rate * self.quantity
