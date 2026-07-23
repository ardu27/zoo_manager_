import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

const resources = {
  en: {
    translation: {
      "welcome": "Welcome to Zoo Manager",
      "animals": "Animals",
      "species": "Species",
      "category": "Category",
      "search": "Search animals...",
      "login": "Login",
      "logout": "Logout",
      "visitor_view": "Visitor View",
      "export": "Export Data",
      "report": "Generate Report"
    }
  },
  ro: {
    translation: {
      "welcome": "Bun venit la Zoo Manager",
      "animals": "Animale",
      "species": "Specie",
      "category": "Categorie",
      "search": "Caută animale...",
      "login": "Autentificare",
      "logout": "Deconectare",
      "visitor_view": "Vizualizare Vizitator",
      "export": "Exportă Date",
      "report": "Generează Raport"
    }
  },
  fr: {
    translation: {
      "welcome": "Bienvenue chez Zoo Manager",
      "animals": "Animaux",
      "species": "Espèce",
      "category": "Catégorie",
      "search": "Rechercher des animaux...",
      "login": "Connexion",
      "logout": "Déconnexion",
      "visitor_view": "Vue Visiteur",
      "export": "Exporter les données",
      "report": "Générer le rapport"
    }
  }
};

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources,
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false
    }
  });

export default i18n;
