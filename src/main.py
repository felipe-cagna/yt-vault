import json
import logging
from services.sync_service import SyncService


def print_object(data):
    json_data = json.dumps(data, indent=4)
    print(json_data)


LOGGER = logging.getLogger(__name__)


def main():
    logging.basicConfig(filename="yt-vault.log", level=logging.INFO)
    LOGGER.info("YT Vault Started")

    service = SyncService()
    service._get_yt_data()
    service._persist_data()

    LOGGER.info("APP closed")

# TODO
#   - Correjir lugares donde hago los logs para que impriman ANTES de ejecución
#   - En vez de printear output y objetos, hacer archivos con los json para ver que datos obtengo y porqué fallan los
#       Converters, DAOs, Models, Syn Service, etc.
#   - Capaz haga falta agregar validations para la api externa, None exceptions, etc
#   - 
if __name__ == "__main__":
    main()
