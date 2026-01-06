# Copyright (c) 2022, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe


@frappe.whitelist()
def get_app_version():
    return frappe.get_attr("secret_codes.__version__")


@frappe.whitelist()
def get_user_info():
    if frappe.session.user == "Guest":
        return {
            "email": "Guest",
            "first_name": "",
            "last_name": "",
            "full_name": "",
            "user_image": "",
            "is_admin": False,
            "is_user": False,
            "country": "",
            "locale": frappe.local.lang or "en",
            "is_v2_instance": False,
            "default_version": "",
            "has_desk_access": False,
            "csrf_token": frappe.sessions.get_csrf_token(),
        }

    user = frappe.get_cached_value(
        "User",
        frappe.session.user,
        ["first_name", "last_name", "user_type", "user_image"],
        as_dict=True,
    )
    if not user:
        frappe.throw("User not found", frappe.DoesNotExistError)

    full_name = " ".join(filter(None, [user.get("first_name"), user.get("last_name")])).strip()
    roles = set(frappe.get_roles(frappe.session.user))
    is_admin = frappe.session.user == "Administrator" or "System Manager" in roles

    return {
        "email": frappe.session.user,
        "first_name": user.get("first_name") or "",
        "last_name": user.get("last_name") or "",
        "full_name": full_name or frappe.session.user,
        "user_image": user.get("user_image") or "",
        "is_admin": is_admin,
        "is_user": frappe.session.user != "Guest",
        "country": frappe.db.get_single_value("System Settings", "country") or "",
        "locale": frappe.db.get_single_value("System Settings", "language")
        or frappe.local.lang
        or "en",
        "is_v2_instance": False,
        "default_version": "",
        "has_desk_access": user.get("user_type") == "System User",
        "csrf_token": frappe.sessions.get_csrf_token(),
    }
