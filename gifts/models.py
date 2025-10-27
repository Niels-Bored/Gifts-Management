from django.db import models
from django.core.exceptions import ValidationError
from django.db.models import Sum


class Person(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nombre")
    expense_limit = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Límite de Gasto"
    )

    class Meta:
        verbose_name = "Persona"
        verbose_name_plural = "Personas"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def total_spent(self):
        """Calcula el total gastado en regalos para esta persona"""
        total = self.gifts.aggregate(total=Sum("price"))["total"]
        return total or 0

    def remaining_budget(self):
        """Calcula el presupuesto restante"""
        return self.expense_limit - self.total_spent()

    total_spent.short_description = "Total Gastado"
    remaining_budget.short_description = "Presupuesto Restante"


class Gift(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nombre del Regalo")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    url = models.URLField(
        max_length=500,
        verbose_name="URL de Compra",
        blank=True,
        null=True,
        help_text="Link al sitio donde comprar el regalo",
    )
    person = models.ForeignKey(
        Person,
        on_delete=models.CASCADE,
        related_name="gifts",
        verbose_name="Persona",
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "Regalo"
        verbose_name_plural = "Regalos"
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} - ${self.price}"

    def clean(self):
        """Valida que no se exceda el límite de gasto de la persona"""
        if self.person:
            # Calcular el total actual sin incluir este regalo
            current_total = (
                self.person.gifts.exclude(pk=self.pk).aggregate(total=Sum("price"))[
                    "total"
                ]
                or 0
            )

            # Sumar el precio de este regalo
            new_total = current_total + self.price

            if new_total > self.person.expense_limit:
                raise ValidationError(
                    f"El total de regalos (${new_total}) excede el límite de "
                    f"gasto de {self.person.name} (${self.person.expense_limit}). "
                    f"Presupuesto restante: ${self.person.expense_limit - current_total}"
                )

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)
