# -*- coding: utf-8 -*-
# Copyright (c) 2024, Anansi and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe import _


def get_data():
	return [
		{
			"label": _("Pharma Management"),
			"icon": "octicon octicon-file-directory",
			"items": [
				{
					"type": "workspace",
					"name": "Pharma Management",
					"label": _("Pharma Management"),
					"description": _("Pharmaceutical Management System"),
					"onboard": 1,
				}
			]
		}
	]
