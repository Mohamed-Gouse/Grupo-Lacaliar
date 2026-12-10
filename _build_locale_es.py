"""Build Spanish locale catalog without GNU gettext binaries."""
from __future__ import annotations

import ast
import re
from pathlib import Path

import polib

ROOT = Path(__file__).resolve().parent
PO_PATH = ROOT / "locale" / "es" / "LC_MESSAGES" / "django.po"
MO_PATH = ROOT / "locale" / "es" / "LC_MESSAGES" / "django.mo"

TRANSLATIONS = {
    "Company": "Empresa",
    "Leadership": "Liderazgo",
    "Business": "Negocios",
    "Approach": "Enfoque",
    "Contact": "Contacto",
    "Real Estate": "Bienes raíces",
    "Real Estate Investment & Asset Management": "Inversión inmobiliaria y gestión de activos",
    "Grupo Lacaliar is a Mexico-based company dedicated to real estate investment and asset management, focused on residential and commercial property.": "Grupo Lacaliar es una empresa con sede en México dedicada a la inversión inmobiliaria y la gestión de activos, enfocada en propiedades residenciales y comerciales.",
    "Grupo Lacaliar is a Mexico-based real estate investment and asset management company focused on residential and commercial property.": "Grupo Lacaliar es una empresa mexicana de inversión inmobiliaria y gestión de activos enfocada en propiedades residenciales y comerciales.",
    "A Mexico-based real estate investment and asset management company focused on residential and commercial property.": "Una empresa mexicana de inversión inmobiliaria y gestión de activos enfocada en propiedades residenciales y comerciales.",
    "Glass office tower photographed from street level": "Torre de oficinas de cristal fotografiada desde la calle",
    "Modern residential facade with a covered entrance": "Fachada residencial moderna con entrada cubierta",
    "Glass-walled corridor in a commercial office": "Pasillo con muros de cristal en una oficina comercial",
    "Open-plan residential interior with a living area and kitchen": "Interior residencial de planta abierta con sala y cocina",
    "Apartment building elevation with repeating balconies": "Fachada de edificio de departamentos con balcones repetidos",
    "Concrete and glass architectural facade": "Fachada arquitectónica de concreto y cristal",
    "About Grupo Lacaliar": "Acerca de Grupo Lacaliar",
    "Grupo Lacaliar is a Mexico-based real estate investment and asset management organization. The firm acquires, sells, invests in, and manages residential and commercial property, with the purpose of creating long-term value in the assets under its care.": "Grupo Lacaliar es una organización mexicana de inversión inmobiliaria y gestión de activos. La firma adquiere, vende, invierte y administra propiedades residenciales y comerciales, con el propósito de crear valor a largo plazo en los activos a su cargo.",
    "Business philosophy": "Filosofía de negocio",
    "Real estate is treated as a long-term asset. Decisions to buy, sell, invest, or manage are weighed for the quality of the property and for the role it can play in the portfolio over time.": "Los bienes raíces se tratan como un activo a largo plazo. Las decisiones de comprar, vender, invertir o administrar se evalúan por la calidad de la propiedad y por el papel que puede desempeñar en el portafolio con el tiempo.",
    "Investment approach": "Enfoque de inversión",
    "The firm considers residential and commercial property for acquisition, sale, and investment. An opportunity is reviewed for how it fits the portfolio and how it can be looked after.": "La firma considera propiedades residenciales y comerciales para adquisición, venta e inversión. Cada oportunidad se revisa por su encaje en el portafolio y por la forma en que puede cuidarse.",
    "Core business activities": "Actividades principales",
    "Residential property acquisition and sales.": "Adquisición y venta de propiedades residenciales.",
    "Commercial property acquisition and sales.": "Adquisición y venta de propiedades comerciales.",
    "Real estate investment.": "Inversión inmobiliaria.",
    "Property asset management.": "Gestión de activos inmobiliarios.",
    "Real estate portfolio management.": "Gestión de portafolio inmobiliario.",
    "Company headquarters": "Sede de la empresa",
    "Grupo Lacaliar is based in Mexico.": "Grupo Lacaliar tiene su sede en México.",
    "Estimated Company Net Worth": "Patrimonio estimado de la empresa",
    "Equity value attributable to the company after obligations. This is not gross asset value and it is not a formal valuation.": "Valor patrimonial atribuible a la empresa después de obligaciones. No es el valor bruto de activos ni una valuación formal.",
    "Total Asset Value": "Valor total de activos",
    "Gross value of assets associated with the company, before netting liabilities. Distinct from company net worth.": "Valor bruto de los activos asociados a la empresa, antes de descontar pasivos. Distinto del patrimonio neto.",
    "Real Estate Portfolio Value": "Valor del portafolio inmobiliario",
    "Value of the residential and commercial property portfolio. A property figure, not a valuation of the company.": "Valor del portafolio de propiedades residenciales y comerciales. Es una cifra inmobiliaria, no una valuación de la empresa.",
    "Total Properties Owned or Managed": "Total de propiedades propias o administradas",
    "Count of properties owned or under management. Not a monetary amount.": "Conteo de propiedades propias o bajo administración. No es un monto monetario.",
    "Investment Portfolio": "Portafolio de inversión",
    "Value of the investment portfolio. Separate from estimated net worth and from gross asset value.": "Valor del portafolio de inversión. Separado del patrimonio estimado y del valor bruto de activos.",
    "Annual Transaction Volume": "Volumen anual de operaciones",
    "Value of acquisitions and sales across a reporting year. A measure of activity, not a balance-sheet total.": "Valor de adquisiciones y ventas en un año de reporte. Es una medida de actividad, no un total de balance.",
    "Net worth": "Patrimonio neto",
    "Estimated company net worth is an equity figure. It is what remains after obligations.": "El patrimonio estimado de la empresa es una cifra de capital. Es lo que permanece después de las obligaciones.",
    "Gross asset value": "Valor bruto de activos",
    "Total asset value is a gross figure. It is not net worth, and it is not a valuation opinion on the company.": "El valor total de activos es una cifra bruta. No es patrimonio neto ni una opinión de valuación sobre la empresa.",
    "Owner, Grupo Lacaliar": "Propietario, Grupo Lacaliar",
    "Owner": "Propietario",
    "He directs the firm’s real estate investment and asset management work in Mexico, across residential and commercial property.": "Dirige el trabajo de inversión inmobiliaria y gestión de activos de la firma en México, en propiedades residenciales y comerciales.",
    "Decisions on acquisition, sale, investment, and management are made with the asset in mind, and with the place that asset holds in the portfolio over time.": "Las decisiones de adquisición, venta, inversión y administración se toman pensando en el activo y en el lugar que ocupa en el portafolio a lo largo del tiempo.",
    "The firm invests in residential and commercial real estate and manages those assets with a long view of value.": "La firma invierte en bienes raíces residenciales y comerciales y administra esos activos con una visión de valor a largo plazo.",
    "Owner's Message": "Mensaje del propietario",
    "We invest in residential and commercial property in Mexico and hold those assets for lasting value. Acquisition, sale, investment, and management are one practice.": "Invertimos en propiedades residenciales y comerciales en México y mantenemos esos activos por su valor duradero. Adquisición, venta, inversión y administración son una sola práctica.",
    "Placeholder. This is not an approved personal statement.": "Texto provisional. Esta no es una declaración personal aprobada.",
    "The firm’s position is a focus on real estate investment and asset management for residential and commercial property in Mexico, with attention to long-term value.": "La posición de la firma es un enfoque en la inversión inmobiliaria y la gestión de activos para propiedades residenciales y comerciales en México, con atención al valor a largo plazo.",
    "Partners and investors will find that position in the work itself: what is acquired, how it is held, and how it is looked after.": "Socios e inversionistas encontrarán esa posición en el trabajo mismo: lo que se adquiere, cómo se mantiene y cómo se cuida.",
    "Director's Message": "Mensaje del director",
    "Each decision is weighed against the portfolio, not against a single transaction. The aim is a clear direction for what the firm buys, holds, and sells.": "Cada decisión se evalúa frente al portafolio, no frente a una sola operación. El objetivo es una dirección clara sobre lo que la firma compra, mantiene y vende.",
    "Director": "Director",
    "No director is named here. Name, designation, and statement will be added when they are confirmed.": "Aquí no se nombra a ningún director. El nombre, el cargo y la declaración se agregarán cuando estén confirmados.",
    "The director’s message will cover strategic direction, business objectives, and the company’s view of growth. Nothing is published as that message until a named director and an approved text are in place.": "El mensaje del director cubrirá la dirección estratégica, los objetivos de negocio y la visión de crecimiento de la empresa. Nada se publica como ese mensaje hasta que haya un director nombrado y un texto aprobado.",
    "The objectives already stated for the firm are to acquire, sell, invest in, and manage residential and commercial real estate assets.": "Los objetivos ya planteados para la firma son adquirir, vender, invertir y administrar activos inmobiliarios residenciales y comerciales.",
    "Management's Message": "Mensaje de la administración",
    "Property under the firm’s care stays in view after it is acquired. Oversight and coordination are how each asset keeps its place in the portfolio.": "La propiedad bajo el cuidado de la firma permanece a la vista después de adquirirse. La supervisión y la coordinación son la forma en que cada activo mantiene su lugar en el portafolio.",
    "Management": "Administración",
    "No management personnel are named here. Names and statements will be added when they are confirmed.": "Aquí no se nombra personal de administración. Los nombres y las declaraciones se agregarán cuando estén confirmados.",
    "The management message will describe how the firm approaches operations, asset management, and relationships with clients and partners. It is withheld until the people and the wording are confirmed.": "El mensaje de la administración describirá cómo la firma aborda las operaciones, la gestión de activos y las relaciones con clientes y socios. Se reserva hasta que las personas y el texto estén confirmados.",
    "Asset management, as the company describes it today, is the ongoing oversight of property so that each asset can keep its place in the portfolio.": "La gestión de activos, como la describe la empresa hoy, es la supervisión continua de la propiedad para que cada activo conserve su lugar en el portafolio.",
    "Residential Real Estate": "Bienes raíces residenciales",
    "Acquisition, sale, investment, and management of residential property as part of the firm’s asset base.": "Adquisición, venta, inversión y administración de propiedad residencial como parte de la base de activos de la firma.",
    "Residential property acquisition": "Adquisición de propiedad residencial",
    "Residential property is acquired when it fits the firm’s investment and portfolio plans.": "La propiedad residencial se adquiere cuando encaja en los planes de inversión y de portafolio de la firma.",
    "Residential property sales": "Venta de propiedad residencial",
    "Residential assets may be sold when a sale is the right step for the portfolio.": "Los activos residenciales pueden venderse cuando la venta es el paso adecuado para el portafolio.",
    "Investment opportunities": "Oportunidades de inversión",
    "Residential property is reviewed as a medium for investment and discussed directly with the relevant parties.": "La propiedad residencial se revisa como medio de inversión y se discute directamente con las partes relevantes.",
    "Asset management": "Gestión de activos",
    "Residential assets under the firm’s care are managed for their condition, their role, and their long-term value.": "Los activos residenciales bajo el cuidado de la firma se administran por su condición, su función y su valor a largo plazo.",
    "Commercial Real Estate": "Bienes raíces comerciales",
    "Acquisition, sale, investment, and portfolio management of commercial property.": "Adquisición, venta, inversión y gestión de portafolio de propiedad comercial.",
    "Commercial property acquisition": "Adquisición de propiedad comercial",
    "Commercial property is acquired as an investment asset, considered for its place in the portfolio.": "La propiedad comercial se adquiere como activo de inversión, considerando su lugar en el portafolio.",
    "Commercial property sales": "Venta de propiedad comercial",
    "Commercial assets may be sold as part of active portfolio management.": "Los activos comerciales pueden venderse como parte de una gestión activa del portafolio.",
    "Commercial asset investments": "Inversiones en activos comerciales",
    "The firm invests in commercial property alongside its residential activity.": "La firma invierte en propiedad comercial junto con su actividad residencial.",
    "Portfolio management": "Gestión de portafolio",
    "Commercial holdings are followed as part of the wider real estate portfolio.": "Las tenencias comerciales se siguen como parte del portafolio inmobiliario más amplio.",
    "Property Asset Management": "Gestión de activos inmobiliarios",
    "Oversight of property assets so that condition, performance, and long-term value stay in view.": "Supervisión de activos inmobiliarios para que la condición, el desempeño y el valor a largo plazo permanezcan a la vista.",
    "Property portfolio oversight": "Supervisión del portafolio inmobiliario",
    "Assets under management are kept in view as a portfolio, not only as individual transactions.": "Los activos bajo administración se mantienen a la vista como portafolio, no solo como operaciones individuales.",
    "Asset performance monitoring": "Seguimiento del desempeño de activos",
    "The firm follows how assets are performing against the purpose set for them.": "La firma da seguimiento al desempeño de los activos frente al propósito definido para ellos.",
    "Property management coordination": "Coordinación de la administración de propiedades",
    "Day-to-day property management is coordinated so that ownership and operations stay aligned.": "La administración cotidiana de la propiedad se coordina para que la propiedad y las operaciones permanezcan alineadas.",
    "Long-term asset value optimization": "Optimización del valor de activos a largo plazo",
    "Management is aimed at protecting and improving asset value over time.": "La administración busca proteger y mejorar el valor del activo con el tiempo.",
    "Real Estate Investment": "Inversión inmobiliaria",
    "A practice of strategy, acquisition, portfolio building, and the evaluation of opportunities.": "Una práctica de estrategia, adquisición, construcción de portafolio y evaluación de oportunidades.",
    "Investment strategy": "Estrategia de inversión",
    "Strategy is the choice of which residential and commercial assets belong in the portfolio, and for how long.": "La estrategia es la elección de qué activos residenciales y comerciales pertenecen al portafolio, y por cuánto tiempo.",
    "Asset acquisition": "Adquisición de activos",
    "Acquisition is how selected property enters the portfolio.": "La adquisición es la forma en que la propiedad seleccionada entra al portafolio.",
    "Portfolio development": "Desarrollo del portafolio",
    "The portfolio takes shape over time through acquisition, holding, and sale of real estate assets.": "El portafolio toma forma con el tiempo mediante la adquisición, tenencia y venta de activos inmobiliarios.",
    "Investment opportunity evaluation": "Evaluación de oportunidades de inversión",
    "Opportunities are evaluated for fit with the portfolio and for the firm’s ability to manage the asset.": "Las oportunidades se evalúan por su encaje con el portafolio y por la capacidad de la firma para administrar el activo.",
    "Creating Value Through Real Estate": "Crear valor a través de los bienes raíces",
    "Grupo Lacaliar’s work follows a small number of disciplines: choosing assets with care, managing them responsibly, and holding a long view of residential and commercial property.": "El trabajo de Grupo Lacaliar sigue un conjunto reducido de disciplinas: elegir activos con cuidado, administrarlos con responsabilidad y mantener una visión de largo plazo sobre la propiedad residencial y comercial.",
    "Strategic property acquisition": "Adquisición estratégica de propiedades",
    "Property is acquired against a purpose in the portfolio, whether the asset is residential or commercial.": "La propiedad se adquiere con un propósito en el portafolio, ya sea residencial o comercial.",
    "Responsible asset management": "Gestión responsable de activos",
    "Assets under the firm’s care are looked after as an ongoing responsibility, not only at the moment of purchase or sale.": "Los activos bajo el cuidado de la firma se atienden como una responsabilidad continua, no solo en el momento de la compra o la venta.",
    "Residential and commercial investment": "Inversión residencial y comercial",
    "Investment covers both residential and commercial property, held as one practice rather than as separate businesses.": "La inversión abarca propiedad residencial y comercial, mantenida como una sola práctica y no como negocios separados.",
    "Long-term value creation": "Creación de valor a largo plazo",
    "The aim is value that can be sustained in the asset.": "El objetivo es un valor que pueda sostenerse en el activo.",
    "Professional management": "Administración profesional",
    "Oversight, coordination, and portfolio discipline are the management standard the company describes for its assets.": "La supervisión, la coordinación y la disciplina de portafolio son el estándar de administración que la empresa describe para sus activos.",
    "Why Grupo Lacaliar": "Por qué Grupo Lacaliar",
    "The firm is organized around investment, asset management, and a long-term view of residential and commercial property.": "La firma se organiza en torno a la inversión, la gestión de activos y una visión de largo plazo sobre la propiedad residencial y comercial.",
    "Strategic Investment Focus": "Enfoque de inversión estratégica",
    "The work is concentrated on investing in real estate assets, including the decision to buy, hold, or sell.": "El trabajo se concentra en invertir en activos inmobiliarios, incluida la decisión de comprar, mantener o vender.",
    "Residential & Commercial Expertise": "Experiencia residencial y comercial",
    "The practice covers residential and commercial property: acquisition, sale, investment, and management of both.": "La práctica abarca propiedad residencial y comercial: adquisición, venta, inversión y administración de ambas.",
    "Asset Management Approach": "Enfoque de gestión de activos",
    "Ownership is paired with management, so assets remain under active oversight after they are acquired.": "La propiedad se acompaña de administración, de modo que los activos permanecen bajo supervisión activa después de adquirirse.",
    "Long-Term Perspective": "Perspectiva de largo plazo",
    "The emphasis is on value that can last, rather than on transaction volume for its own sake.": "El énfasis está en un valor que pueda durar, más que en el volumen de operaciones por sí mismo.",
    "Leadership-Driven Strategy": "Estrategia impulsada por el liderazgo",
    "Strategy follows ownership: what the firm acquires, what it holds, and how those assets are managed over time.": "La estrategia sigue a la propiedad: lo que la firma adquiere, lo que mantiene y cómo se administran esos activos con el tiempo.",
    "Let's Build Opportunities Together": "Construyamos oportunidades juntos",
    "Write to Grupo Lacaliar about real estate investment, asset management, or a residential or commercial property matter.": "Escriba a Grupo Lacaliar sobre inversión inmobiliaria, gestión de activos o un asunto de propiedad residencial o comercial.",
    "Grupo Lacaliar | Real Estate Investment & Asset Management": "Grupo Lacaliar | Inversión inmobiliaria y gestión de activos",
    "Strategic Real Estate Investments. Lasting Value.": "Inversiones inmobiliarias estratégicas. Valor duradero.",
    "Grupo Lacaliar is dedicated to real estate investment and asset management, focusing on residential and commercial properties across Mexico.": "Grupo Lacaliar se dedica a la inversión inmobiliaria y a la gestión de activos, con enfoque en propiedades residenciales y comerciales en todo México.",
    "About Grupo Lacaliar | Real Estate Investment": "Acerca de Grupo Lacaliar | Inversión inmobiliaria",
    "About Grupo Lacaliar, a Mexico-based real estate investment and asset management company. Philosophy, approach, activities, and headquarters.": "Acerca de Grupo Lacaliar, una empresa mexicana de inversión inmobiliaria y gestión de activos. Filosofía, enfoque, actividades y sede.",
    "A Mexico-based real estate investment and asset management organization.": "Una organización mexicana de inversión inmobiliaria y gestión de activos.",
    "Leadership & Vision | Grupo Lacaliar": "Liderazgo y visión | Grupo Lacaliar",
    "Leadership at Grupo Lacaliar: how ownership directs investment and asset management across residential and commercial property.": "Liderazgo en Grupo Lacaliar: cómo la propiedad dirige la inversión y la gestión de activos en propiedad residencial y comercial.",
    "Leadership & Vision": "Liderazgo y visión",
    "Ownership and direction of the firm’s investment and asset management work.": "Propiedad y dirección del trabajo de inversión y gestión de activos de la firma.",
    "Our Business & Services | Grupo Lacaliar": "Nuestros negocios y servicios | Grupo Lacaliar",
    "Residential real estate, commercial real estate, property asset management, and real estate investment at Grupo Lacaliar.": "Bienes raíces residenciales, bienes raíces comerciales, gestión de activos inmobiliarios e inversión inmobiliaria en Grupo Lacaliar.",
    "Our Business & Services": "Nuestros negocios y servicios",
    "Grupo Lacaliar buys, sells, invests in, and manages residential and commercial real estate assets.": "Grupo Lacaliar compra, vende, invierte y administra activos inmobiliarios residenciales y comerciales.",
    "Our Approach | Grupo Lacaliar": "Nuestro enfoque | Grupo Lacaliar",
    "How Grupo Lacaliar approaches acquisition, asset management, residential and commercial investment, and long-term value.": "Cómo Grupo Lacaliar aborda la adquisición, la gestión de activos, la inversión residencial y comercial y el valor a largo plazo.",
    "A long view of residential and commercial property, held and managed with care.": "Una visión de largo plazo de la propiedad residencial y comercial, mantenida y administrada con cuidado.",
    "Contact Us | Grupo Lacaliar": "Contáctenos | Grupo Lacaliar",
    "Contact Grupo Lacaliar about real estate investment and asset management in Mexico.": "Contacte a Grupo Lacaliar sobre inversión inmobiliaria y gestión de activos en México.",
    "Send a message to the team.": "Envíe un mensaje al equipo.",
    "Privacy Policy | Grupo Lacaliar": "Aviso de privacidad | Grupo Lacaliar",
    "How Grupo Lacaliar handles information submitted through this website.": "Cómo Grupo Lacaliar maneja la información enviada a través de este sitio web.",
    "Legal": "Legal",
    "Privacy Policy": "Aviso de privacidad",
    "How messages sent through this website are handled.": "Cómo se manejan los mensajes enviados a través de este sitio web.",
    "Monetary indicators are denominated in %(currency)s.": "Los indicadores monetarios se denominan en %(currency)s.",
    "Each monetary indicator is labeled with its currency (%(listed)s).": "Cada indicador monetario está etiquetado con su moneda (%(listed)s).",
    "Monetary indicators are labeled USD or MXN.": "Los indicadores monetarios se etiquetan en USD o MXN.",
    "Count — not a monetary amount": "Conteo — no es un monto monetario",
    "Denominated in %(currency)s": "Denominado en %(currency)s",
    "Name": "Nombre",
    "Your name": "Su nombre",
    "Email": "Correo electrónico",
    "Phone": "Teléfono",
    "Subject": "Asunto",
    "How can we help?": "¿Cómo podemos ayudarle?",
    "Message": "Mensaje",
    "Your message": "Su mensaje",
    "Enter a name using letters, spaces, apostrophes, or hyphens.": "Ingrese un nombre con letras, espacios, apóstrofos o guiones.",
    "Use digits and standard phone characters only.": "Use solo dígitos y caracteres telefónicos estándar.",
    "Enter a phone number, including the country code if needed.": "Ingrese un número telefónico, incluido el código de país si es necesario.",
    "Enter a subject.": "Ingrese un asunto.",
    "Thank you. Your message has been received.": "Gracias. Su mensaje ha sido recibido.",
    "Language": "Idioma",
    "home": "inicio",
    "Primary": "Principal",
    "Open menu": "Abrir menú",
    "Menu": "Menú",
    "Close": "Cerrar",
    "Mobile": "Móvil",
    "Skip to content": "Saltar al contenido",
    "Strategic Real Estate Investments.": "Inversiones inmobiliarias estratégicas.",
    "Lasting Value.": "Valor duradero.",
    "Discover Our Company": "Conozca nuestra empresa",
    "Contact Our Team": "Contacte a nuestro equipo",
    "Read the company profile": "Lea el perfil de la empresa",
    "Four practices cover the firm’s work across residential and commercial real estate.": "Cuatro prácticas cubren el trabajo de la firma en bienes raíces residenciales y comerciales.",
    "View this practice": "Ver esta práctica",
    "Editorial": "Editorial",
    "Messages from Our Leadership": "Mensajes de nuestro liderazgo",
    "Short notes on ownership, direction, and the care of the firm’s assets.": "Notas breves sobre la propiedad, la dirección y el cuidado de los activos de la firma.",
    "Read the leadership page": "Lea la página de liderazgo",
    "The firm": "La firma",
    "Overview": "Panorama",
    "Company overview": "Panorama de la empresa",
    "The company is based in %(location)s and works in %(industry)s as a %(business_type)s practice.": "La empresa tiene su sede en %(location)s y trabaja en %(industry)s como una práctica de %(business_type)s.",
    "Philosophy": "Filosofía",
    "Investment": "Inversión",
    "Activities": "Actividades",
    "Location": "Ubicación",
    "Details": "Detalles",
    "Reach the team": "Comuníquese con el equipo",
    "Send a message": "Enviar un mensaje",
    "All fields are required.": "Todos los campos son obligatorios.",
    "Please correct the following.": "Corrija lo siguiente.",
    "Website": "Sitio web",
    "Send message": "Enviar mensaje",
    "This notice describes how this website handles information. It is not a substitute for a review by the company’s counsel before publication.": "Este aviso describe cómo este sitio web maneja la información. No sustituye una revisión por el consejo legal de la empresa antes de su publicación.",
    "Who we are": "Quiénes somos",
    "%(name)s is a real estate investment and asset management company based in %(location)s.": "%(name)s es una empresa de inversión inmobiliaria y gestión de activos con sede en %(location)s.",
    "Information you submit": "Información que usted envía",
    "The contact form collects your name, email address, phone number, subject, and message. Those details are stored in the website database so the message can be read and answered.": "El formulario de contacto recopila su nombre, correo electrónico, teléfono, asunto y mensaje. Esos datos se almacenan en la base de datos del sitio para que el mensaje pueda leerse y responderse.",
    "How it is used": "Cómo se utiliza",
    "Messages are used to respond to the inquiry they contain. This site does not sell that information, and it does not include advertising or analytics tools.": "Los mensajes se usan para responder a la consulta que contienen. Este sitio no vende esa información y no incluye publicidad ni herramientas de analítica.",
    "Cookies": "Cookies",
    "The site uses a cookie only where needed to protect the contact form from cross-site requests. It does not set marketing cookies.": "El sitio usa una cookie solo cuando es necesario para proteger el formulario de contacto de solicitudes entre sitios. No establece cookies de marketing.",
    "Contact details on this site": "Datos de contacto en este sitio",
    "The company can be reached at <a href=\"mailto:%(email)s\">%(email)s</a>. The office is in %(location)s.": "Puede contactar a la empresa en <a href=\"mailto:%(email)s\">%(email)s</a>. La oficina está en %(location)s.",
    "Asking about your message": "Consultas sobre su mensaje",
    "To ask about a message you sent, use the <a href=\"%(contact_url)s\">contact form</a> and include enough detail for the message to be identified.": "Para preguntar por un mensaje que envió, use el <a href=\"%(contact_url)s\">formulario de contacto</a> e incluya suficiente detalle para identificar el mensaje.",
    "Breadcrumb": "Miga de pan",
    "Home": "Inicio",
    "Navigation": "Navegación",
    "Services": "Servicios",
    "All rights reserved.": "Todos los derechos reservados.",
    "Financial profile": "Perfil financiero",
    "Company at a Glance": "La empresa en cifras",
    "Counts are separate from money.": "Los conteos son distintos del dinero.",
    "Page not found": "Página no encontrada",
    "The page you requested is not on the Grupo Lacaliar website.": "La página que solicitó no está en el sitio web de Grupo Lacaliar.",
    "The address may be out of date, or the page may have been moved.": "La dirección puede estar desactualizada, o la página puede haberse movido.",
    "Back to home": "Volver al inicio",
    "Messages": "Mensajes",
}


def normalize(text: str) -> str:
    return (
        text.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\xa0", " ")
        .replace("â\x80\x99", "'")
        .replace("â€™", "'")
    )


def unescape_python_string(value: str) -> str:
    """Decode common escapes without corrupting non-ASCII UTF-8 characters."""
    return (
        value.replace(r"\\", "\0")
        .replace(r"\n", "\n")
        .replace(r"\t", "\t")
        .replace(r"\"", '"')
        .replace(r"\'", "'")
        .replace("\0", "\\")
    )


NORMALIZED_TRANSLATIONS = {normalize(key): value for key, value in TRANSLATIONS.items()}


def collect_msgids() -> set[str]:
    msgids: set[str] = set()

    content = (ROOT / "website" / "content.py").read_text(encoding="utf-8")
    tree = ast.parse(content)

    class Visitor(ast.NodeVisitor):
        def visit_Call(self, node: ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"_", "gettext_runtime"}:
                if node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                    msgids.add(node.args[0].value)
            self.generic_visit(node)

    Visitor().visit(tree)

    for py in [ROOT / "website" / "forms.py", ROOT / "website" / "views.py"]:
        text = py.read_text(encoding="utf-8")
        for match in re.finditer(r'_\(\s*"((?:\\.|[^"\\])*)"\s*\)', text):
            msgids.add(unescape_python_string(match.group(1)))
        for match in re.finditer(r"_\(\s*'((?:\\.|[^'\\])*)'\s*\)", text):
            msgids.add(unescape_python_string(match.group(1)))

    for html in (ROOT / "templates").rglob("*.html"):
        text = html.read_text(encoding="utf-8")
        for match in re.finditer(r"""\{%\s*trans\s+"((?:\\.|[^"\\])*)"\s*%\}""", text):
            msgids.add(unescape_python_string(match.group(1)))
        for match in re.finditer(r"""\{%\s*trans\s+'((?:\\.|[^'\\])*)'\s*%\}""", text):
            msgids.add(unescape_python_string(match.group(1)))
        for match in re.finditer(
            r"\{%\s*blocktrans(?:\s+[^%]*)?%\}\s*(.*?)\s*\{%\s*endblocktrans\s*%\}",
            text,
            flags=re.S,
        ):
            raw = match.group(1)
            raw = re.sub(r"\{\{\s*(\w+)\s*\}\}", r"%(\1)s", raw)
            raw = re.sub(r"\s+", " ", raw).strip()
            if raw:
                msgids.add(raw)

    return msgids


def main() -> None:
    PO_PATH.parent.mkdir(parents=True, exist_ok=True)
    msgids = collect_msgids()
    msgids.update(TRANSLATIONS.keys())

    po = polib.POFile()
    po.metadata = {
        "Project-Id-Version": "Grupo Lacaliar",
        "Language": "es",
        "MIME-Version": "1.0",
        "Content-Type": "text/plain; charset=UTF-8",
        "Content-Transfer-Encoding": "8bit",
        "Plural-Forms": "nplurals=2; plural=(n != 1);",
    }

    missing = []
    for msgid in sorted(msgids, key=normalize):
        if not msgid.strip():
            continue
        msgstr = TRANSLATIONS.get(msgid) or NORMALIZED_TRANSLATIONS.get(normalize(msgid), "")
        entry = polib.POEntry(msgid=msgid, msgstr=msgstr)
        if not entry.msgstr:
            missing.append(msgid)
        po.append(entry)

    po.save(str(PO_PATH))
    po.save_as_mofile(str(MO_PATH))
    print(f"Wrote {PO_PATH} with {len(po)} entries")
    print(f"Wrote {MO_PATH}")
    if missing:
        print(f"Missing translations: {len(missing)}")
        for item in missing[:40]:
            print(" -", item[:120])
    else:
        print("All extracted strings have Spanish translations.")


if __name__ == "__main__":
    main()
