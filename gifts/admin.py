from django.contrib import admin
from django.core.exceptions import ValidationError
from django.db.models import Sum
from django.utils.html import format_html
from .models import Person, Gift


class GiftInline(admin.TabularInline):
    model = Gift
    extra = 1
    fields = ("name", "price", "url")

    def get_formset(self, request, obj=None, **kwargs):
        formset = super().get_formset(request, obj, **kwargs)
        original_clean = formset.clean

        def clean_with_validation(self):
            original_clean(self)
            if obj:
                total = sum(
                    form.cleaned_data.get("price", 0)
                    for form in self.forms
                    if form.cleaned_data and not form.cleaned_data.get("DELETE", False)
                )
                if total > obj.expense_limit:
                    raise ValidationError(
                        f"El total de regalos (${total}) excede el límite de "
                        f"gasto (${obj.expense_limit})"
                    )

        formset.clean = clean_with_validation
        return formset


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "expense_limit",
        "total_spent",
        "remaining_budget",
        "global_budget_info",
        "global_spent_info",
        "global_diff_info",
    )
    search_fields = ("name",)

    def get_inline_instances(self, request, obj=None):
        if obj is None:
            return []
        return super().get_inline_instances(request, obj)

    def get_inlines(self, request, obj):
        if obj is None:
            return []
        return [GiftInline]

    def total_spent(self, obj):
        return f"${obj.total_spent():.2f}"

    total_spent.short_description = "Total Gastado"

    def remaining_budget(self, obj):
        remaining = obj.remaining_budget()
        return f"${remaining:.2f}"

    remaining_budget.short_description = "Presupuesto Restante"

    def global_budget_info(self, obj):
        if obj.pk == Person.objects.first().pk:
            total = Person.objects.aggregate(total=Sum("expense_limit"))["total"] or 0
            return f"${total:.2f}"
        return ""

    global_budget_info.short_description = "🌍 PRESUPUESTO TOTAL"

    def global_spent_info(self, obj):
        if obj.pk == Person.objects.first().pk:
            total = Gift.objects.aggregate(total=Sum("price"))["total"] or 0
            return f"${total:.2f}"
        return ""

    global_spent_info.short_description = "🌍 GASTADO TOTAL"

    def global_diff_info(self, obj):
        if obj.pk == Person.objects.first().pk:
            total_budgets = (
                Person.objects.aggregate(total=Sum("expense_limit"))["total"] or 0
            )
            total_spent = Gift.objects.aggregate(total=Sum("price"))["total"] or 0
            diff = total_budgets - total_spent
            return f"${diff:.2f}"
        return ""

    global_diff_info.short_description = "🌍 DISPONIBLE"


@admin.register(Gift)
class GiftAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "price",
        "person",
        "get_remaining_budget",
        "view_url_link",
        "global_budget_info",
        "global_spent_info",
        "global_diff_info",
    )
    list_filter = ("person",)
    search_fields = ("name", "person__name")
    autocomplete_fields = ["person"]
    fields = ("name", "price", "url", "person")

    def view_url_link(self, obj):
        if obj.url:
            return format_html('<a href="{}" target="_blank">Ver sitio</a>', obj.url)
        return "-"

    view_url_link.short_description = "Link"

    def get_remaining_budget(self, obj):
        if obj.person:
            remaining = obj.person.remaining_budget()
            return f"${remaining:.2f}"
        return "N/A"

    get_remaining_budget.short_description = "Presupuesto Restante de la Persona"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "person":
            kwargs["queryset"] = Person.objects.annotate(spent=Sum("gifts__price"))
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    def global_budget_info(self, obj):
        if obj.pk == Gift.objects.first().pk:
            total = Person.objects.aggregate(total=Sum("expense_limit"))["total"] or 0
            return f"${total:.2f}"
        return ""

    global_budget_info.short_description = "🌍 PRESUPUESTO TOTAL"

    def global_spent_info(self, obj):
        if obj.pk == Gift.objects.first().pk:
            total = Gift.objects.aggregate(total=Sum("price"))["total"] or 0
            return f"${total:.2f}"
        return ""

    global_spent_info.short_description = "🌍 GASTADO TOTAL"

    def global_diff_info(self, obj):
        if obj.pk == Gift.objects.first().pk:
            total_budgets = (
                Person.objects.aggregate(total=Sum("expense_limit"))["total"] or 0
            )
            total_spent = Gift.objects.aggregate(total=Sum("price"))["total"] or 0
            diff = total_budgets - total_spent
            return f"${diff:.2f}"
        return ""

    global_diff_info.short_description = "🌍 DISPONIBLE"
