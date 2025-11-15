# Custom UI for Universal Asset Valuation

This folder contains custom HTML/CSS/JavaScript interfaces for the asset valuation system.

## 📁 File Structure

```
ui/
├── templates/
│   └── index.html          # Main valuation interface
├── static/
│   ├── css/
│   │   └── style.css       # Custom styling
│   └── js/
│       └── app.js          # JavaScript functionality
├── admin.html              # Admin panel for model management
└── README.md               # This file
```

## 🎨 Pages Overview

### 1. **Main Interface** (`templates/index.html`)
- **Purpose**: User-facing valuation forms
- **Features**: 
  - Tabbed interface for Buildings/Cars/Land
  - Dynamic forms with validation
  - Real-time results display
  - Responsive design

### 2. **Admin Panel** (`admin.html`)
- **Purpose**: Model management and training
- **Features**:
  - Train all models
  - Check model status
  - Upload new training data
  - View training logs

## 🚀 How to Use

### Option 1: With Flask Backend
```bash
# Start the API server
python3 ../api_server.py

# Open in browser
http://localhost:5000
```

### Option 2: Standalone (Static Files)
```bash
# Serve static files
python3 -m http.server 8000

# Open in browser
http://localhost:8000/templates/index.html
```

## 🎯 Integration with Web Applications

### For Custom Web Apps, You Need:

#### **Minimum Pages Required:**
1. **Main Valuation Page** - User interface for getting valuations
2. **Admin Panel** - Model management (optional for end users)

#### **Additional Pages (Optional):**
3. **Dashboard** - Overview of recent valuations
4. **History** - Past valuation records
5. **Settings** - User preferences and configurations

### **API Endpoints Used:**
- `POST /api/predict` - Get asset valuation
- `GET /api/features/{asset_type}` - Get required features
- `POST /api/train` - Train models
- `GET /api/status` - Check model status

## 🔧 Customization

### **CSS Variables** (in style.css):
```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --success-color: #28a745;
    --error-color: #dc3545;
}
```

### **JavaScript Configuration** (in app.js):
```javascript
class AssetValuationApp {
    constructor() {
        this.apiBase = 'http://localhost:5000/api'; // Change API URL
        // ... other config
    }
}
```

## 📱 Responsive Design

The UI is fully responsive and works on:
- ✅ Desktop computers
- ✅ Tablets
- ✅ Mobile phones

## 🎨 Design Features

- **Modern gradient backgrounds**
- **Smooth animations and transitions**
- **Interactive form elements**
- **Loading spinners**
- **Error handling with user-friendly messages**
- **Clean, professional layout**

## 🔌 Integration Examples

### React/Vue/Angular Integration:
```javascript
// Example API call from any frontend framework
const getValuation = async (assetType, features) => {
    const response = await fetch('/api/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ asset_type: assetType, features })
    });
    return response.json();
};
```

### WordPress/PHP Integration:
```php
// Example PHP integration
$data = json_encode([
    'asset_type' => 'buildings',
    'features' => [1, 2000, 7, 8, 1.1]
]);

$response = wp_remote_post('http://localhost:5000/api/predict', [
    'body' => $data,
    'headers' => ['Content-Type' => 'application/json']
]);
```

## 🎯 Production Deployment

For production use:
1. **Change API URLs** from localhost to your domain
2. **Add authentication** if needed
3. **Implement HTTPS** for security
4. **Add rate limiting** to prevent abuse
5. **Set up monitoring** for model performance