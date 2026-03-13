# -*- coding: utf-8 -*-
# Copyright (c) 2024, Anansi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Doctor(Document):
	def validate(self):
		# Add any validation logic here
		pass
