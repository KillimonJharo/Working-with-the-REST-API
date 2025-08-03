СПИСОК КОМАНД

1. GET все книги:
Invoke-RestMethod -Uri "http://localhost:5000/books" -Method Get

2. GET книгу по ID:
Invoke-RestMethod -Uri "http://localhost:5000/books/1" -Method Get

3. POST добавить книгу:
$body = @{
    "title" = "Новая книга"
    "author" = "Новый автор"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/books" `
    -Method Post `
    -Headers @{"Content-Type"="application/json"} `
    -Body $body

4. PUT обновить книгу:
$body = @{
    "title" = "Обновлённое название"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/books/1" `
    -Method Put `
    -Headers @{"Content-Type"="application/json"} `
    -Body $body

5. DELETE удалить книгу:
Invoke-RestMethod -Uri "http://localhost:5000/books/1" -Method Delete