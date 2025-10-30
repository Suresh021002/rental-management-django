from decimal import Decimal
from django.shortcuts import get_object_or_404
from django.db import transaction
from .models import Unit
import logging

logger = logging.getLogger('rental_app')

class ValidationError(Exception): pass

def d(x): return Decimal(str(x or 0))

@transaction.atomic
def validate_unit_pricing(unit_id):
    unit = get_object_or_404(Unit.objects.select_related('rule','fees'), pk=unit_id)
    rule, fees = unit.rule, unit.fees
    logger.info(f"Validating Unit {unit.name}")

    current_total = d(unit.current_rent)+d(unit.current_mtm)+d(fees.current_parking)+d(fees.current_laundry)+d(fees.current_storage)
    proposed_fees_total = d(fees.proposed_parking)+d(fees.proposed_laundry)+d(fees.proposed_storage)
    proposed_total = d(unit.proposed_rent)+d(unit.proposed_mtm)+proposed_fees_total

    MPRI, MMTM, MTRI = d(rule.MPRI), d(rule.MMTM), d(rule.MTRI)

    if MPRI>MTRI or MMTM>MTRI:
        raise ValidationError('Invalid rule percentages.')

    max_rent = d(unit.current_rent)*(1+MPRI/100)
    if d(unit.proposed_rent)>max_rent:
        raise ValidationError('Proposed rent exceeds allowed increase based on MPRI.')

    max_total = current_total*(1+MTRI/100)
    max_mtm = current_total*(MMTM/100)
    mtm_calc = max_total - (d(unit.proposed_rent)+proposed_fees_total)
    allowed_mtm = min(max_mtm, mtm_calc)
    if d(unit.proposed_mtm)>allowed_mtm:
        raise ValidationError('Proposed month-to-month fee exceeds allowed limit.')

    allowed_fees = max_total - (d(unit.proposed_rent)+d(unit.proposed_mtm))
    if proposed_fees_total>allowed_fees:
        raise ValidationError('Proposed fees exceed allowed total rent increase.')

    return {'status':'OK','current_total':current_total,'proposed_total':proposed_total,'max_rent':max_rent,'allowed_mtm':allowed_mtm,'allowed_fees':allowed_fees}
