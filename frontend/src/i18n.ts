import i18n from "i18next";
import { initReactI18next } from "react-i18next";
import LanguageDetector from "i18next-browser-languagedetector";

import commonES from "./locales/es/common.json";
import commonEN from "./locales/en/common.json";

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources: {
      es: { common: commonES },
      en: { common: commonEN },
    },
    defaultNS: "common",
    fallbackLng: "es",
    interpolation: { escapeValue: false },
  });

export default i18n;
