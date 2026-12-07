from diagrams import Diagram, Edge
from diagrams.programming.framework import Spring
from diagrams.programming.language import Kotlin
from diagrams.onprem.queue import Kafka

# Define custom edge styles for sequence flow
def sequence_edge(label="", **kwargs):
    return Edge(label=label, style="solid", **kwargs)

# Create the diagram
with Diagram("Create Order Sequence", show=False, direction="TB"):  # Top-to-bottom flow
    
    # Define components
    client = Spring("Client")
    order_controller = Spring("OrderController")
    order_service = Spring("OrderApplicationService")
    command_handler = Spring("OrderCreationCommandHandler")
    create_order_use_case = Kotlin("CreateOrderUseCase")
    customer_repo = Kotlin("CustomerRepository")
    restaurant_repo = Kotlin("RestaurantRepository")
    order_creation_service = Kotlin("OrderCreationDomainService")
    order_repo = Kotlin("OrderRepository")
    event_publisher = Spring("OrderCreatedEventPublisher")
    kafka_producer = Kafka("KafkaProducer")
    
    # Define sequence flow
    client >> sequence_edge("1. POST /orders") >> order_controller
    order_controller >> sequence_edge("2. createOrder(command)") >> order_service
    order_service >> sequence_edge("3. handle(command)") >> command_handler
    command_handler >> sequence_edge("4. createOrder(command)") >> create_order_use_case
    create_order_use_case >> sequence_edge("5. findBy(customerId)") >> customer_repo
    customer_repo >> sequence_edge("6. return customer") >> create_order_use_case
    create_order_use_case >> sequence_edge("7. findRestaurantInformation(restaurantId, productIds)") >> restaurant_repo
    restaurant_repo >> sequence_edge("8. return restaurant") >> create_order_use_case
    create_order_use_case >> sequence_edge("9. createOrderCommandToOrder(command)") >> create_order_use_case
    create_order_use_case >> sequence_edge("10. invoke(order, restaurant)") >> order_creation_service
    order_creation_service >> sequence_edge("11. return OrderCreatedEvent") >> create_order_use_case
    create_order_use_case >> sequence_edge("12. save(order)") >> order_repo
    order_repo >> sequence_edge("13. return saved order") >> create_order_use_case
    create_order_use_case >> sequence_edge("14. return OrderCreatedEvent") >> command_handler
    command_handler >> sequence_edge("15. publish(event)") >> event_publisher
    event_publisher >> sequence_edge("16. send(event)") >> kafka_producer
    command_handler >> sequence_edge("17. return CreateOrderResponse") >> order_service
    order_service >> sequence_edge("18. return CreateOrderResponse") >> order_controller
    order_controller >> sequence_edge("19. return HTTP response") >> client