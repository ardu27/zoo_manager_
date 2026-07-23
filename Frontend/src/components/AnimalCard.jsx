import React, { useContext } from 'react';
import { Link } from 'react-router-dom';
import { LanguageContext } from '../context/LanguageContext';

const AnimalCard = ({ animal }) => {
    const { t } = useContext(LanguageContext);
    return (
        <div className="animal-card">
            <div className="animal-card-content">
                <h3>{animal.species}</h3>
                <div className="badges">
                    <span className="badge category">{animal.category}</span>
                    <span className={`badge diet ${animal.dietType.toLowerCase()}`}>{animal.dietType}</span>
                </div>
                <p><strong>{t('habitat')}:</strong> {animal.habitat}</p>
                <p><strong>{t('weight')}:</strong> {animal.avgWeight} kg</p>
                <p><strong>{t('age')}:</strong> {animal.avgAge} yrs</p>
                <Link to={`/animals/${animal.id}`} className="btn-details">{t('details')}</Link>
            </div>
        </div>
    );
};

export default AnimalCard;
