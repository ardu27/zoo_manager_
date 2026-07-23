import React from 'react';

const SpecimenCard = ({ specimen }) => {
    const imgUrl = specimen.images && specimen.images.length > 0 
        ? `http://127.0.0.1:8000/catalog/${specimen.images[0]}` 
        : '/no-image.png';

    return (
        <div className="specimen-card">
            <img src={imgUrl} alt="Specimen" onError={(e) => e.target.src='/no-image.png'} />
            <div className="specimen-info">
                <p><strong>Loc:</strong> {specimen.location}</p>
                <p><strong>Age:</strong> {specimen.age}</p>
                <p><strong>Weight:</strong> {specimen.weight} kg</p>
            </div>
        </div>
    );
};

export default SpecimenCard;
