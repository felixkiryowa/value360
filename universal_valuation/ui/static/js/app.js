// Universal Asset Valuation - JavaScript

class AssetValuationApp {
    constructor() {
        this.currentAsset = 'buildings';
        this.apiBase = 'http://localhost:5000/api';
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.updateSliderValues();
    }

    setupEventListeners() {
        // Tab switching
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.switchAssetType(e.target.dataset.asset);
            });
        });

        // Form submissions
        document.querySelectorAll('.valuation-form').forEach(form => {
            form.addEventListener('submit', (e) => {
                e.preventDefault();
                this.handleFormSubmit(e.target);
            });
        });

        // Slider value updates
        document.querySelectorAll('.slider').forEach(slider => {
            slider.addEventListener('input', (e) => {
                this.updateSliderValue(e.target);
            });
        });
    }

    switchAssetType(assetType) {
        // Update active tab
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        document.querySelector(`[data-asset="${assetType}"]`).classList.add('active');

        // Show corresponding form
        document.querySelectorAll('.asset-form').forEach(form => {
            form.classList.remove('active');
        });
        document.getElementById(`${assetType}-form`).classList.add('active');

        this.currentAsset = assetType;
        this.hideResults();
    }

    updateSliderValue(slider) {
        const valueSpan = slider.parentNode.querySelector('.slider-value');
        if (valueSpan) {
            valueSpan.textContent = slider.value;
        }
    }

    updateSliderValues() {
        document.querySelectorAll('.slider').forEach(slider => {
            this.updateSliderValue(slider);
        });
    }

    async handleFormSubmit(form) {
        const formData = new FormData(form);
        const features = [];
        
        // Get feature order for current asset type
        const featureOrder = await this.getFeatureOrder(this.currentAsset);
        
        // Build features array in correct order
        featureOrder.forEach(featureName => {
            const value = formData.get(featureName);
            features.push(parseFloat(value));
        });

        this.showLoading();
        
        try {
            const prediction = await this.getPrediction(this.currentAsset, features);
            this.showResults(prediction, features, featureOrder);
        } catch (error) {
            this.showError(error.message);
        }
    }

    async getFeatureOrder(assetType) {
        try {
            const response = await fetch(`${this.apiBase}/features/${assetType}`);
            const data = await response.json();
            
            if (data.success) {
                return data.features;
            } else {
                throw new Error(data.error);
            }
        } catch (error) {
            throw new Error('Failed to get feature information');
        }
    }

    async getPrediction(assetType, features) {
        try {
            const response = await fetch(`${this.apiBase}/predict`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    asset_type: assetType,
                    features: features
                })
            });

            const data = await response.json();
            
            if (data.success) {
                return data;
            } else {
                throw new Error(data.error);
            }
        } catch (error) {
            throw new Error('Failed to get prediction: ' + error.message);
        }
    }

    showLoading() {
        document.getElementById('loading').style.display = 'block';
        document.getElementById('results').style.display = 'none';
        this.hideError();
    }

    hideLoading() {
        document.getElementById('loading').style.display = 'none';
    }

    showResults(prediction, features, featureNames) {
        this.hideLoading();
        
        const resultsDiv = document.getElementById('results');
        const valueDiv = resultsDiv.querySelector('.result-value');
        const detailsDiv = resultsDiv.querySelector('.result-details');

        // Show prediction value
        valueDiv.textContent = prediction.formatted_prediction;

        // Show input details
        let detailsHTML = '<h4>Input Summary:</h4><ul>';
        featureNames.forEach((name, index) => {
            const displayName = name.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
            detailsHTML += `<li><strong>${displayName}:</strong> ${features[index]}</li>`;
        });
        detailsHTML += '</ul>';
        
        detailsDiv.innerHTML = detailsHTML;
        
        resultsDiv.style.display = 'block';
        resultsDiv.scrollIntoView({ behavior: 'smooth' });
    }

    hideResults() {
        document.getElementById('results').style.display = 'none';
    }

    showError(message) {
        this.hideLoading();
        
        // Remove existing error messages
        this.hideError();
        
        // Create error element
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error';
        errorDiv.innerHTML = `<strong>Error:</strong> ${message}`;
        
        // Insert after the current form
        const activeForm = document.querySelector('.asset-form.active');
        activeForm.parentNode.insertBefore(errorDiv, activeForm.nextSibling);
    }

    hideError() {
        const existingError = document.querySelector('.error');
        if (existingError) {
            existingError.remove();
        }
    }

    // Utility method to format feature names for display
    formatFeatureName(name) {
        return name.replace(/_/g, ' ')
                  .replace(/\b\w/g, l => l.toUpperCase());
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new AssetValuationApp();
});

// Add some utility functions for enhanced UX
function animateValue(element, start, end, duration) {
    const startTime = performance.now();
    const startValue = start;
    const endValue = end;
    
    function updateValue(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        
        const currentValue = startValue + (endValue - startValue) * progress;
        element.textContent = `$${Math.round(currentValue).toLocaleString()}`;
        
        if (progress < 1) {
            requestAnimationFrame(updateValue);
        }
    }
    
    requestAnimationFrame(updateValue);
}