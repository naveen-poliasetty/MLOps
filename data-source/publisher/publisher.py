from publisher_service import PublisherService
from logger import logger


def main():

    logger.info("Starting Publisher Service...")

    publisher = PublisherService()

    publisher.publish_next_batch()

    logger.info("Publisher Finished Successfully.")


if __name__ == "__main__":
    main()