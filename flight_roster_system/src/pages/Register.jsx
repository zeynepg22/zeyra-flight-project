import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom'; 
import axios from 'axios'; 
import './login.css';

import cloudImage from '/cloud.svg';
import planeImage from '/zeyra-logo.svg';

const Register = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  
  const [error, setError] = useState(''); 
  const [success, setSuccess] = useState(false);
  
  const navigate = useNavigate();

  const handleRegister = async (e) => {
    e.preventDefault();
    setError(''); 
    setSuccess(false);

    if (password !== confirmPassword) {
        setError("Passwords do not match!");
        return;
    }

    const apiUrl = import.meta.env.VITE_API_URL;

    try {
      const response = await axios.post(`${apiUrl}/api/register/`, {
        username: username,
        password: password
      });

      if (response.status === 201) {
          setSuccess(true);
          setTimeout(() => {
              navigate('/login');
          }, 2000);
      }
    } catch (err) {
      if (!apiUrl) {
        setError("API address not found (check .env file!)");
      } else if (err.response && err.response.data) {
        setError(JSON.stringify(err.response.data));
      } else {
        setError("Cannot connect to server. Is Backend running?");
      }
    }
  };

  return (
    <div className="login-container">
      
      <div className="login-left">
        
        <div className="clouds-container">
          <img src={cloudImage} className="cloud-item c1" alt="cloud" />
          <img src={cloudImage} className="cloud-item c2" alt="cloud" />
          <img src={cloudImage} className="cloud-item c3" alt="cloud" />
          <img src={cloudImage} className="cloud-item c4" alt="cloud" />
          <img src={cloudImage} className="cloud-item c5" alt="cloud" />
        </div>

        <div className="login-form-wrapper">
          
          <div className="welcome-container">
            <h2 className="welcome-title">
              Yeni Hesap Oluştur
            </h2>
            <p className="welcome-subtitle">
              Sisteme giriş yapabilmek için kaydolun.
            </p>
          </div>
          
          <form onSubmit={handleRegister} className="input-group">
            
            {error && (
              <div style={{ color: 'red', marginBottom: '10px', fontSize: '14px', fontWeight: 'bold' }}>
                {error}
              </div>
            )}

            {success && (
              <div style={{ color: 'green', marginBottom: '10px', fontSize: '14px', fontWeight: 'bold' }}>
                Hesap başarıyla oluşturuldu! Giriş sayfasına yönlendiriliyorsunuz...
              </div>
            )}

            <div className="input-group">
              <label htmlFor="username">Username:</label> 
              <input 
                id="username"    
                type="text" 
                className="styled-input"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                required 
              />
            </div>

            <div className="input-group" style={{ marginTop: '15px' }}>
              <label htmlFor="password">Password:</label> 
              <input 
                id="password"   
                type="password" 
                className="styled-input"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
            </div>

            <div className="input-group" style={{ marginTop: '15px' }}>
              <label htmlFor="confirmPassword">Confirm Password:</label> 
              <input 
                id="confirmPassword"   
                type="password" 
                className="styled-input"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                required
              />
            </div>

            <button type="submit" className="login-btn" style={{ marginTop: '20px' }}>
              Sign Up
            </button>

            <div style={{ marginTop: '15px', textAlign: 'center' }}>
                <Link to="/login" style={{ color: 'white', textDecoration: 'underline' }}>
                    Already have an account? Login
                </Link>
            </div>
          </form>
        </div>

      </div>

      <div className="login-right">
        <img src={planeImage} alt="Airplane Illustration" className="plane-illustration" />
      </div>

    </div>
  );
};

export default Register;
