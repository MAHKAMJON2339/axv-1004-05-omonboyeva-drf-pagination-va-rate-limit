# Loyiha: DRF Pagination va Rate Limiting (Throttling) API
# Muallif: Omonboyeva Kumushoy Maqsud qizi (1004-guruh, 10-sinf)

from rest_framework.throttling import UserRateThrottle, AnonRateThrottle

class BurstAnonThrottle(AnonRateThrottle):
    rate = "20/min"

class SustainedUserThrottle(UserRateThrottle):
    rate = "120/hour"
