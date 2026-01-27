// App.jsx - VERSÃO FINAL
import React, { useState } from 'react';
import MainLayout from './layouts/MainLayout';
import Home from './pages/home';
import PropertyDetails from './pages/PropertyDetails';
import './App.css';

function App() {
  const [currentView, setCurrentView] = useState('home');
  const [selectedPropertyId, setSelectedPropertyId] = useState(null);

  const handlePropertyClick = (propertyId) => {
    console.log('🟢 Property clicked, ID:', propertyId);
    console.log('🟢 Type of ID:', typeof propertyId);
    setSelectedPropertyId(propertyId);
    setCurrentView('property-details');
  };
  
  const handleBackToHome = () => {
    console.log('🔵 Back to home');
    setCurrentView('home');
    setSelectedPropertyId(null);
  };

  return (
    <MainLayout>
      <div className="app">
        {currentView === 'home' ? (
          <Home onPropertyClick={handlePropertyClick} />
        ) : (
          <PropertyDetails 
            propertyId={selectedPropertyId}
            onBack={handleBackToHome}
          />
        )}
      </div>
    </MainLayout>
  );
}

export default App;