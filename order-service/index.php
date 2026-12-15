<?php

// DATABASE CONFIGURATION

$host = getenv("DB_HOST");
$dbname = getenv("DB_NAME");
$username = getenv("DB_USER");
$password = getenv("DB_PASS");

// DATABASE CONNECTION

try {

    $pdo = new PDO(
        "mysql:host=$host;dbname=$dbname;charset=utf8mb4",
        $username,
        $password
    );

    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
    $pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);

} catch (PDOException $e) {

    http_response_code(500);

    header("Content-Type: application/json");

    echo json_encode([
        "error" => "Database connection failed"
    ]);

    exit;
}

// CREATE ORDERS TABLE

$pdo->exec("
    CREATE TABLE IF NOT EXISTS orders (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        book_id INT NOT NULL,
        quantity INT NOT NULL,
        order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
");

// JSON RESPONSE HELPER

function respond($data, $statusCode = 200) {

    header("Content-Type: application/json");

    http_response_code($statusCode);

    echo json_encode($data);

    exit;
}

// REQUEST INFORMATION

$method = $_SERVER["REQUEST_METHOD"];

$path = parse_url($_SERVER["REQUEST_URI"], PHP_URL_PATH);

$path = rtrim($path, "/");

$parts = explode("/", trim($path, "/"));

$order_id = isset($parts[1]) ? (int)$parts[1] : null;


// READ - GET ALL ORDERS

if ($method == "GET" && $path == "/orders") {

    $stmt = $pdo->query("SELECT * FROM orders ORDER BY id");

    respond($stmt->fetchAll());

}


// READ - GET ONE ORDER

elseif ($method == "GET" && $order_id) {

    $stmt = $pdo->prepare(
        "SELECT * FROM orders WHERE id = ?"
    );

    $stmt->execute([$order_id]);

    $order = $stmt->fetch();

    if ($order) {

        respond($order);

    } else {

        respond(["message" => "Order not found"], 404);

    }

}


// CREATE - ADD A NEW ORDER

elseif ($method == "POST" && $path == "/orders") {

    $data = json_decode(file_get_contents("php://input"), true);

    if (!is_array($data)) {
        respond(["message" => "Invalid JSON data"], 400);
    }

    if (
        !isset($data["user_id"]) ||
        !isset($data["book_id"]) ||
        !isset($data["quantity"])
    ) {
        respond(["message" => "Missing order information"], 400);
    }

    $stmt = $pdo->prepare("
        INSERT INTO orders (user_id, book_id, quantity)
        VALUES (?, ?, ?)
    ");

    $stmt->execute([
        $data["user_id"],
        $data["book_id"],
        $data["quantity"]
    ]);

    respond([
        "message" => "Order added",
        "id" => $pdo->lastInsertId()
    ], 201);

}


// UPDATE - UPDATE AN ORDER

elseif ($method == "PUT" && $order_id) {

    $data = json_decode(file_get_contents("php://input"), true);

    if (!is_array($data)) {
        respond(["message" => "Invalid JSON data"], 400);
    }

    if (
        !isset($data["user_id"]) ||
        !isset($data["book_id"]) ||
        !isset($data["quantity"])
    ) {
        respond(["message" => "Missing order information"], 400);
    }

    $stmt = $pdo->prepare("
        UPDATE orders
        SET user_id = ?, book_id = ?, quantity = ?
        WHERE id = ?
    ");

    $stmt->execute([
        $data["user_id"],
        $data["book_id"],
        $data["quantity"],
        $order_id
    ]);

    $check = $pdo->prepare(
        "SELECT * FROM orders WHERE id = ?"
    );

    $check->execute([$order_id]);

    $order = $check->fetch();

    if (!$order) {
        respond(["message" => "Order not found"], 404);
    }

    respond([
        "message" => "Order updated",
        "order" => $order
    ]);

}


// DELETE - DELETE AN ORDER

elseif ($method == "DELETE" && $order_id) {

    $stmt = $pdo->prepare(
        "DELETE FROM orders WHERE id = ?"
    );

    $stmt->execute([$order_id]);

    if ($stmt->rowCount() == 0) {
        respond(["message" => "Order not found"], 404);
    }

    respond(["message" => "Order deleted"]);

}


// INVALID ENDPOINT

else {

    respond(["message" => "Endpoint not found"], 404);

}

