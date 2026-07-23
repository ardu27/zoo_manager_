import React, { useState, useContext, useEffect } from 'react';
import { getAllAnimals, createAnimal, updateAnimal, deleteAnimal, exportAnimals } from '../controllers/AnimalController';
import { getSpecimensByAnimalId, createSpecimen, updateSpecimen, deleteSpecimen } from '../controllers/SpecimenController';
import { LanguageContext } from '../context/LanguageContext';
import Modal from '../components/Modal';

const EmployeeDashboard = () => {
    const { t } = useContext(LanguageContext);
    const [animals, setAnimals] = useState([]);
    const [specimens, setSpecimens] = useState([]);
    const [selectedAnimalId, setSelectedAnimalId] = useState(null);

    // Modals
    const [isAnimalModalOpen, setIsAnimalModalOpen] = useState(false);
    const [isSpecimenModalOpen, setIsSpecimenModalOpen] = useState(false);
    const [isSpecimenListOpen, setIsSpecimenListOpen] = useState(false);

    // Forms
    const [animalForm, setAnimalForm] = useState({ id: '', species: '', category: '', dietType: '', habitat: '', avgWeight: '', avgAge: '' });
    const [specimenForm, setSpecimenForm] = useState({ id: '', animal_id: '', location: '', weight: '', age: '', images: [] });

    useEffect(() => { fetchAnimals(); }, []);

    const fetchAnimals = async () => {
        try {
            const data = await getAllAnimals();
            setAnimals(data);
        } catch (err) { console.error(err); }
    };

    const fetchSpecimens = async (animalId) => {
        try {
            const data = await getSpecimensByAnimalId(animalId);
            setSpecimens(data);
            setSelectedAnimalId(animalId);
            setIsSpecimenListOpen(true);
        } catch (err) { console.error(err); }
    };

    // Animal CRUD
    const handleSaveAnimal = async (e) => {
        e.preventDefault();
        try {
            const payload = { ...animalForm, avgWeight: parseFloat(animalForm.avgWeight), avgAge: parseInt(animalForm.avgAge) };
            if (animalForm.id) {
                await updateAnimal(animalForm.id, payload);
            } else {
                await createAnimal(payload);
            }
            setIsAnimalModalOpen(false);
            fetchAnimals();
        } catch (err) { alert('Save Animal failed'); }
    };

    const handleDeleteAnimal = async (id) => {
        if (!window.confirm('Delete animal?')) return;
        try {
            await deleteAnimal(id);
            fetchAnimals();
        } catch (err) { alert('Delete failed'); }
    };

    // Specimen CRUD
    const handleSaveSpecimen = async (e) => {
        e.preventDefault();
        try {
            const imgArray = specimenForm.imageUrl ? [specimenForm.imageUrl] : ['images/no-image.png'];
            const payload = { ...specimenForm, weight: parseFloat(specimenForm.weight), age: parseInt(specimenForm.age), images: imgArray };
            if (specimenForm.id) {
                await updateSpecimen(specimenForm.id, payload);
            } else {
                await createSpecimen(payload);
            }
            setIsSpecimenModalOpen(false);
            fetchSpecimens(specimenForm.animal_id);
        } catch (err) { alert('Save Specimen failed'); }
    };

    const handleDeleteSpecimen = async (id) => {
        if (!window.confirm('Delete specimen?')) return;
        try {
            await deleteSpecimen(id);
            fetchSpecimens(selectedAnimalId);
        } catch (err) { alert('Delete failed'); }
    };

    const openAnimalEdit = (a) => { setAnimalForm(a); setIsAnimalModalOpen(true); };
    const openAnimalAdd = () => { setAnimalForm({ id: '', species: '', category: '', dietType: '', habitat: '', avgWeight: '', avgAge: '' }); setIsAnimalModalOpen(true); };

    const openSpecimenEdit = (s) => { 
        setSpecimenForm({...s, imageUrl: s.images && s.images.length > 0 ? s.images[0] : ''}); 
        setIsSpecimenModalOpen(true); 
    };
    const openSpecimenAdd = () => { 
        setSpecimenForm({ id: '', animal_id: selectedAnimalId, location: '', weight: '', age: '', imageUrl: '' }); 
        setIsSpecimenModalOpen(true); 
    };

    const handleExport = async (format) => {
        try {
            const blobData = await exportAnimals(format);
            const blob = new Blob([blobData]);
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `animals.${format}`;
            a.click();
        } catch (err) { alert('Export failed'); }
    };

    return (
        <div className="dashboard">
            <h1>{t('employee_dashboard')}</h1>
            
            <div style={{ display: 'flex', gap: '1rem', marginBottom: '1rem' }}>
                <button onClick={openAnimalAdd} className="btn-primary">{t('add_animal')}</button>
                <button onClick={() => handleExport('csv')} className="btn-primary">Export CSV</button>
                <button onClick={() => handleExport('json')} className="btn-primary">Export JSON</button>
                <button onClick={() => handleExport('xml')} className="btn-primary">Export XML</button>
                <button onClick={() => handleExport('doc')} className="btn-primary">Export DOCX</button>
            </div>

            <table className="users-table">
                <thead>
                    <tr><th>{t('species')}</th><th>{t('category')}</th><th>{t('diet')}</th><th>{t('habitat')}</th><th>{t('weight')}</th><th>{t('age')}</th><th>{t('actions')}</th></tr>
                </thead>
                <tbody>
                    {animals.map(a => (
                        <tr key={a.id}>
                            <td>{a.species}</td><td>{a.category}</td><td>{a.dietType}</td><td>{a.habitat}</td><td>{a.avgWeight}</td><td>{a.avgAge}</td>
                            <td>
                                <button onClick={() => fetchSpecimens(a.id)} className="btn-primary" style={{marginRight: '0.5rem', background: '#2c3e50', color: 'white'}}>{t('view_specimens')}</button>
                                <button onClick={() => openAnimalEdit(a)} className="btn-primary" style={{marginRight: '0.5rem'}}>{t('edit')}</button>
                                <button onClick={() => handleDeleteAnimal(a.id)} className="btn-primary" style={{background: 'darkred', color: 'white'}}>{t('delete')}</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>

            {/* Animal Modal */}
            <Modal isOpen={isAnimalModalOpen} onClose={() => setIsAnimalModalOpen(false)} title={animalForm.id ? t('edit_animal') : t('add_animal')}>
                <form onSubmit={handleSaveAnimal} className="crud-form">
                    <input required placeholder={t('species')} value={animalForm.species} onChange={e => setAnimalForm({...animalForm, species: e.target.value})} />
                    <input required placeholder={t('category')} value={animalForm.category} onChange={e => setAnimalForm({...animalForm, category: e.target.value})} />
                    <input required placeholder={t('diet')} value={animalForm.dietType} onChange={e => setAnimalForm({...animalForm, dietType: e.target.value})} />
                    <input required placeholder={t('habitat')} value={animalForm.habitat} onChange={e => setAnimalForm({...animalForm, habitat: e.target.value})} />
                    <input required placeholder={t('weight')} type="number" step="0.1" value={animalForm.avgWeight} onChange={e => setAnimalForm({...animalForm, avgWeight: e.target.value})} />
                    <input required placeholder={t('age')} type="number" value={animalForm.avgAge} onChange={e => setAnimalForm({...animalForm, avgAge: e.target.value})} />
                    <button type="submit" className="btn-primary">{t('save')}</button>
                </form>
            </Modal>

            {/* Specimen List Modal */}
            <Modal isOpen={isSpecimenListOpen} onClose={() => setIsSpecimenListOpen(false)} title={`${t('specimens_for')} ID: ${selectedAnimalId}`}>
                <button onClick={openSpecimenAdd} className="btn-primary" style={{marginBottom: '1rem', background: '#e67e22', color: 'white'}}>{t('add_specimen_to_animal')}</button>
                <table className="users-table">
                    <thead><tr><th>ID</th><th>{t('location')}</th><th>{t('weight')}</th><th>{t('age')}</th><th>{t('images')}</th><th>{t('actions')}</th></tr></thead>
                    <tbody>
                        {specimens.map(s => (
                            <tr key={s.id}>
                                <td>{s.id}</td><td>{s.location}</td><td>{s.weight}</td><td>{s.age}</td>
                                <td>{s.images && s.images[0]}</td>
                                <td>
                                    <button onClick={() => openSpecimenEdit(s)} className="btn-primary" style={{marginRight: '0.5rem'}}>{t('edit')}</button>
                                    <button onClick={() => handleDeleteSpecimen(s.id)} className="btn-primary" style={{background: 'darkred', color: 'white'}}>{t('delete')}</button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </Modal>

            {/* Specimen Edit/Add Modal */}
            <Modal isOpen={isSpecimenModalOpen} onClose={() => setIsSpecimenModalOpen(false)} title={specimenForm.id ? t('edit') : t('add_specimen_to_animal')}>
                <form onSubmit={handleSaveSpecimen} className="crud-form">
                    <input required placeholder={t('location')} value={specimenForm.location} onChange={e => setSpecimenForm({...specimenForm, location: e.target.value})} />
                    <input required placeholder={t('weight')} type="number" step="0.1" value={specimenForm.weight} onChange={e => setSpecimenForm({...specimenForm, weight: e.target.value})} />
                    <input required placeholder={t('age')} type="number" value={specimenForm.age} onChange={e => setSpecimenForm({...specimenForm, age: e.target.value})} />
                    <input placeholder={t('image_path')} value={specimenForm.imageUrl || ''} onChange={e => setSpecimenForm({...specimenForm, imageUrl: e.target.value})} />
                    <button type="submit" className="btn-primary">Save</button>
                </form>
            </Modal>
        </div>
    );
};

export default EmployeeDashboard;
