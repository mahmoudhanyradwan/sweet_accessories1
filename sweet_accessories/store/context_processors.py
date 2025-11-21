from .models import Wallet

def wallets(request):
    active_wallets = Wallet.objects.filter(is_active=True)
    return {'wallets': active_wallets}