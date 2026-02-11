# Stock Alert

Smart inventory monitoring for retail stores. Automated, precise, and professional.

## Description

Stock Alert is a web-based inventory management system designed for retail stores. It provides an intuitive interface for monitoring stock levels, updating inventory, viewing history, and managing reorder levels. The application uses AI insights to help optimize inventory management.

## Features

- **Dashboard**: Overview of current inventory status
- **Stock Updates**: Add or reduce stock quantities with reasons and remarks
- **History Tracking**: View detailed history of all stock changes
- **Reorder Alerts**: Monitor products that need reordering based on minimum limits
- **Real-time Updates**: AJAX-powered interface for seamless user experience
- **Responsive Design**: Works on desktop and mobile devices

## Tech Stack

- **Backend**: Python with FastAPI
- **Frontend**: HTML5, CSS3, JavaScript
- **Templating**: Jinja2
- **Data Storage**: CSV files (inventory.csv, history.csv)
- **Deployment**: Uvicorn ASGI server

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd stockalert
   ```

2. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

4. Open your browser and navigate to `http://127.0.0.1:8000`

## Usage

- **Home Page**: Landing page with overview
- **Dashboard**: Main inventory overview
- **Update Stock**: Modify stock levels for products
- **History**: View all stock change logs
- **Reorder Levels**: Check products below minimum stock

## API Endpoints

- `GET /` - Home page
- `GET /dashboard` - Dashboard page
- `GET /update` - Stock update page
- `GET /history` - History page
- `GET /reorder` - Reorder levels page
- `POST /api/update-stock` - Update stock (JSON payload)
- `GET /api/inventory` - Get full inventory
- `GET /api/history` - Get stock change history
- `GET /api/reorder-levels` - Get reorder alerts
- `GET /api/products` - Get product list
- `GET /api/product/{id}` - Get specific product details

## Project Structure

```
stockalert/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   ├── inventory.csv        # Inventory data
│   ├── history.csv          # Stock change history
│   ├── static/              # Static files (CSS, JS)
│   └── templates/           # HTML templates
├── README.md                # This file
└── TODO.md                  # Development tasks
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, email support@stockalert.com or join our Slack channel.
