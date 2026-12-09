import React, { useState } from 'react';
import './PredictionForm.css';

const PredictionForm = () => {
    // Mapping of state codes to complete names
    const statesMap = {
        "AC": "Acre",
        "AL": "Alagoas",
        "AP": "Amapá",
        "AM": "Amazonas",
        "BA": "Bahia",
        "CE": "Ceará",
        "DF": "Distrito Federal",
        "ES": "Espírito Santo",
        "GO": "Goiás",
        "MA": "Maranhão",
        "MT": "Mato Grosso",
        "MS": "Mato Grosso do Sul",
        "MG": "Minas Gerais",
        "PA": "Pará",
        "PB": "Paraíba",
        "PR": "Paraná",
        "PE": "Pernambuco",
        "PI": "Piauí",
        "RJ": "Rio de Janeiro",
        "RN": "Rio Grande do Norte",
        "RS": "Rio Grande do Sul",
        "RO": "Rondônia",
        "RR": "Roraima",
        "SC": "Santa Catarina",
        "SP": "São Paulo",
        "SE": " Sergipe",
        "TO": "Tocantins"
    };

    const states = Object.keys(statesMap);

    const [formData, setFormData] = useState({
        customer_state: '',
        seller_state: '',
        product_weight: ''
    });
    const [prediction, setPrediction] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError(null);
        setPrediction(null);

        try {
            const response = await fetch('http://localhost:5000/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData),
            });

            if (!response.ok) {
                throw new Error(`Error: ${response.statusText}`);
            }

            const result = await response.json();
            setPrediction(result.predicted_freight_value);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="form-container">
            <div className="form-card">
                <h2>Freight Value Predictor</h2>
                <p>Enter delivery details to estimate shipping cost</p>
                
                <form onSubmit={handleSubmit}>
                    <div className="input-group">
                        <label>Customer State</label>
                        <select name="customer_state" value={formData.customer_state} onChange={handleChange} required>
                            <option value="" disabled>Select State</option>
                            {states.map(code => (
                                <option key={code} value={code}>
                                    {code} - {statesMap[code]}
                                </option>
                            ))}
                        </select>
                    </div>

                    <div className="input-group">
                        <label>Seller State</label>
                        <select name="seller_state" value={formData.seller_state} onChange={handleChange} required>
                            <option value="" disabled>Select State</option>
                            {states.map(code => (
                                <option key={code} value={code}>
                                    {code} - {statesMap[code]}
                                </option>
                            ))}
                        </select>
                    </div>

                    <div className="input-group">
                        <label>Product Weight (g)</label>
                        <input 
                            type="number" 
                            name="product_weight" 
                            value={formData.product_weight} 
                            onChange={handleChange} 
                            placeholder="e.g. 500" 
                            required 
                        />
                    </div>

                    <button type="submit" disabled={loading}>
                        {loading ? 'Calculating...' : 'Predict Freight'}
                    </button>
                </form>

                {error && <div className="error-msg">{error}</div>}
                
                {prediction !== null && (
                    <div className="result-container">
                        <span>Estimated Freight Value:</span>
                        <span className="result-value">R$ {prediction.toFixed(2)}</span>
                    </div>
                )}
            </div>
        </div>
    );
};

export default PredictionForm;
