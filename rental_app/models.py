from django.db import models
from django.core.exceptions import ValidationError

class Rule(models.Model):
    name = models.CharField(max_length=200)
    MPRI = models.DecimalField(max_digits=6, decimal_places=2)
    MMTM = models.DecimalField(max_digits=6, decimal_places=2)
    MTRI = models.DecimalField(max_digits=6, decimal_places=2)

    def clean(self):
        if self.MPRI > self.MTRI:
            raise ValidationError('MPRI must be <= MTRI')
        if self.MMTM > self.MTRI:
            raise ValidationError('MMTM must be <= MTRI')

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Fees(models.Model):
    current_parking = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    current_laundry = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    current_storage = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    proposed_parking = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    proposed_laundry = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    proposed_storage = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Fees #{self.id}"


class Unit(models.Model):
    name = models.CharField(max_length=200)
    current_rent = models.DecimalField(max_digits=10, decimal_places=2)
    proposed_rent = models.DecimalField(max_digits=10, decimal_places=2)
    current_mtm = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    proposed_mtm = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    rule = models.ForeignKey(Rule, on_delete=models.PROTECT)
    fees = models.OneToOneField(Fees, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
