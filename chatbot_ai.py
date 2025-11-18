"""
Triventa Tech Ltd - Advanced AI Chatbot Engine
High-class NLP-powered conversational AI system
"""

import re
import json
from datetime import datetime
from typing import List, Dict, Tuple
import random

class TriventaChatbot:
    """
    Advanced AI Chatbot powered by Triventa Tech Ltd
    Features: Intent Recognition, Entity Extraction, Context Management, Sentiment Analysis
    """
    
    def __init__(self):
        self.conversation_context = {}
        self.user_sessions = {}
        
        # Advanced Intent Patterns
        self.intent_patterns = {
            'greeting': [
                r'\b(hi|hello|hey|greetings|good\s+(morning|afternoon|evening))\b',
                r'\bwhat\'?s\s+up\b',
                r'\bhowdy\b'
            ],
            'product_search': [
                r'\b(show|find|search|looking\s+for|need|want)\s+(me\s+)?(a\s+)?(laptop|phone|tablet|monitor|computer|device)',
                r'\bdo\s+you\s+(have|sell)\b',
                r'\bwhat\s+(products|items|electronics)\b'
            ],
            'product_recommendation': [
                r'\b(recommend|suggest|best|top|good)\s+(laptop|phone|tablet|monitor|product)',
                r'\bwhat\s+(should|would)\s+(i|you)\s+(buy|get|recommend)',
                r'\bhelp\s+me\s+choose\b'
            ],
            'price_inquiry': [
                r'\bhow\s+much\s+(is|does|cost)',
                r'\bprice\s+(of|for)',
                r'\b(cheap|affordable|budget|expensive)\b',
                r'\bunder\s+\$?\d+',
                r'\bcost\b'
            ],
            'comparison': [
                r'\b(compare|difference|versus|vs|better)\b',
                r'\bwhich\s+(is|one)\s+(better|best)',
                r'\b(A|B)\s+or\s+(B|A)\b'
            ],
            'specifications': [
                r'\b(specs?|specifications?|features?|details?)\b',
                r'\bwhat\s+(are|is)\s+the\s+(specs?|features?)',
                r'\btell\s+me\s+(about|more)\b'
            ],
            'availability': [
                r'\b(in\s+stock|available|availability)\b',
                r'\bcan\s+i\s+(buy|purchase|order)',
                r'\bwhen\s+(will|can)\s+i\s+get\b'
            ],
            'shipping': [
                r'\b(shipping|delivery|ship|deliver)\b',
                r'\bhow\s+(long|soon|fast)',
                r'\bwhen\s+will\s+it\s+arrive\b'
            ],
            'payment': [
                r'\b(payment|pay|credit\s+card|paypal)\b',
                r'\baccepted\s+payment\b',
                r'\bhow\s+(do|can)\s+i\s+pay\b'
            ],
            'return_policy': [
                r'\b(return|refund|exchange)\b',
                r'\bmoney\s+back\b',
                r'\bwarranty\b'
            ],
            'human_handoff': [
                r'\b(human|person|agent|representative|talk\s+to\s+someone)\b',
                r'\bspeak\s+to\s+(a\s+)?(human|person)',
                r'\bnot\s+helpful\b'
            ],
            'help': [
                r'\b(help|assist|support)\b',
                r'\bwhat\s+can\s+you\s+do\b',
                r'\bhow\s+(does|do)\s+this\s+work\b'
            ],
            'about_company': [
                r'\b(about|who\s+(are\s+)?you|company|business)\b',
                r'\btriventa\b',
                r'\bwhat\s+is\s+this\s+(site|website|store)\b'
            ]
        }
        
        # Entity patterns for extraction
        self.entity_patterns = {
            'price': r'\$?\d+(?:,\d{3})*(?:\.\d{2})?',
            'product_category': r'\b(laptop|phone|smartphone|tablet|monitor|computer|accessory|headphone|mouse)\b',
            'brand': r'\b(apple|samsung|dell|asus|hp|lenovo|google|sony|microsoft)\b',
            'urgency': r'\b(urgent|asap|immediately|soon|quick|fast)\b'
        }
        
        # Sentiment keywords
        self.positive_words = ['good', 'great', 'excellent', 'amazing', 'love', 'perfect', 'awesome', 'fantastic']
        self.negative_words = ['bad', 'terrible', 'awful', 'hate', 'poor', 'worst', 'horrible', 'disappointed']
        self.neutral_words = ['okay', 'fine', 'alright', 'maybe', 'perhaps', 'consider']
    
    def analyze_intent(self, message: str) -> Tuple[str, float]:
        """
        Advanced intent recognition using pattern matching and confidence scoring
        Returns: (intent, confidence_score)
        """
        message_lower = message.lower()
        intent_scores = {}
        
        for intent, patterns in self.intent_patterns.items():
            score = 0
            for pattern in patterns:
                if re.search(pattern, message_lower):
                    score += 1
            if score > 0:
                intent_scores[intent] = score / len(patterns)
        
        if intent_scores:
            best_intent = max(intent_scores.items(), key=lambda x: x[1])
            return best_intent[0], best_intent[1]
        
        return 'general_query', 0.3
    
    def extract_entities(self, message: str) -> Dict[str, List[str]]:
        """
        Extract entities like prices, products, brands from message
        """
        entities = {}
        message_lower = message.lower()
        
        for entity_type, pattern in self.entity_patterns.items():
            matches = re.findall(pattern, message_lower)
            if matches:
                entities[entity_type] = matches
        
        return entities
    
    def analyze_sentiment(self, message: str) -> Tuple[str, float]:
        """
        Sentiment analysis: positive, negative, or neutral
        Returns: (sentiment, confidence)
        """
        message_lower = message.lower()
        words = message_lower.split()
        
        positive_count = sum(1 for word in words if word in self.positive_words)
        negative_count = sum(1 for word in words if word in self.negative_words)
        neutral_count = sum(1 for word in words if word in self.neutral_words)
        
        total = positive_count + negative_count + neutral_count
        
        if total == 0:
            return 'neutral', 0.5
        
        if positive_count > negative_count:
            return 'positive', positive_count / total
        elif negative_count > positive_count:
            return 'negative', negative_count / total
        else:
            return 'neutral', neutral_count / total if neutral_count > 0 else 0.5
    
    def get_context_aware_response(self, intent: str, entities: Dict, sentiment: str, 
                                   message: str, products: List[Dict] = None) -> Dict:
        """
        Generate intelligent, context-aware responses based on intent and entities
        """
        responses = {
            'greeting': [
                "Hello! I'm the Triventa Tech AI Assistant. How can I help you find the perfect tech product today?",
                "Hi there! Welcome to our store. I'm powered by Triventa Tech's advanced AI. What are you looking for?",
                "Greetings! I'm here to assist you with our electronics. What can I help you with?"
            ],
            'product_search': self._get_product_search_response(entities, products),
            'product_recommendation': self._get_recommendation_response(entities, products),
            'price_inquiry': self._get_price_response(entities, products),
            'comparison': [
                "I'd be happy to compare products for you! Could you tell me which specific models you're interested in?",
                "Great question! To give you an accurate comparison, which products would you like me to compare?",
                "I can help compare features, prices, and specifications. Which items are you considering?"
            ],
            'specifications': [
                "I can provide detailed specifications! Which product are you interested in learning more about?",
                "I have all the technical details at hand. Which device would you like to know more about?",
                "Sure! I can share complete specs. Just let me know which product you're curious about."
            ],
            'availability': [
                "All our displayed products are currently in stock and ready to ship! Would you like to place an order?",
                "Great news! We have stock available. Most items ship within 24 hours. What would you like to order?",
                "We maintain excellent inventory levels. Items are in stock and ready for immediate delivery!"
            ],
            'shipping': [
                "We offer **FREE shipping on orders over $50**! Standard delivery takes 3-5 business days, and express shipping is available.",
                "Shipping is fast and reliable:\n• Free on orders $50+\n• Standard: 3-5 days\n• Express: 1-2 days\n• International: 7-14 days",
                "We ship quickly! Most orders are processed within 24 hours. You'll get tracking info immediately."
            ],
            'payment': [
                "We accept all major payment methods:\n• Credit/Debit Cards (Visa, Mastercard, Amex)\n• PayPal\n• Apple Pay\n• Google Pay\n\nAll transactions are 100% secure!",
                "Payment is easy and secure! We support credit cards, PayPal, Apple Pay, and more. Your data is encrypted.",
                "Multiple payment options available: Cards, PayPal, digital wallets. Checkout is secure and takes just minutes!"
            ],
            'return_policy': [
                "We offer a **30-day money-back guarantee**! If you're not satisfied, return it for a full refund. Plus, all products come with manufacturer warranty.",
                "Your satisfaction is guaranteed:\n• 30-day returns\n• Full refund or exchange\n• Manufacturer warranty included\n• No restocking fees",
                "Easy returns within 30 days! We also provide warranty support. Shop with confidence!"
            ],
            'human_handoff': [
                "I'd be happy to connect you with our human support team! You can:\n• Call: +1 (555) 123-4567\n• Email: support@techshop.com\n• Live Chat: Available Mon-Fri 9AM-6PM\n\nIs there anything else I can help with?",
                "No problem! Our customer service team is ready to help:\n📞 +1 (555) 123-4567\n📧 support@techshop.com\n\nMeanwhile, is there anything I can assist with?",
                "I understand! You can reach a human agent at +1 (555) 123-4567 or support@techshop.com. They're available Mon-Fri, 9AM-6PM PST."
            ],
            'help': [
                "I'm your AI shopping assistant, powered by **Triventa Tech Ltd**! I can help you:\n• Find products\n• Compare specifications\n• Check prices & availability\n• Answer shipping questions\n• Provide recommendations\n\nWhat would you like help with?",
                "I'm here to make your shopping easy! I can assist with product search, recommendations, pricing, specifications, and more. What are you interested in?",
                "As your AI assistant, I can help you discover the perfect tech products. Just ask me anything about our electronics, prices, shipping, or recommendations!"
            ],
            'about_company': [
                "Welcome! This store is powered by **Triventa Tech Ltd**'s cutting-edge AI chatbot technology. We specialize in premium electronics with AI-driven customer support. Our chatbot uses advanced NLP to understand your needs and provide personalized assistance!",
                "This platform showcases **Triventa Tech Ltd**'s enterprise-grade AI chatbot solution. We combine natural language processing, intent recognition, and context awareness to deliver human-like conversations. Interested in our AI chatbot services? Visit www.triventatech.com!",
                "**Triventa Tech Ltd** powers this intelligent shopping experience! Our AI uses:\n• Natural Language Processing (NLP)\n• Intent Recognition\n• Sentiment Analysis\n• Context Management\n• Real-time Product Integration\n\nWe build custom AI chatbots for businesses. Want one for your company?"
            ],
            'general_query': [
                "That's an interesting question! Could you provide a bit more detail so I can assist you better?",
                "I want to help! Could you rephrase that or give me more context?",
                "I'm not quite sure I understood. Could you elaborate on what you're looking for?"
            ]
        }
        
        # Adjust response based on sentiment
        response_list = responses.get(intent, responses['general_query'])
        if isinstance(response_list, str):
            response_text = response_list
        else:
            response_text = random.choice(response_list)
        
        # Add sentiment-aware prefix for negative sentiment
        if sentiment == 'negative':
            response_text = "I sense you might be frustrated. Let me help! " + response_text
        
        # Generate smart suggestions
        suggestions = self._generate_smart_suggestions(intent, entities)
        
        return {
            'response': response_text,
            'intent': intent,
            'sentiment': sentiment,
            'entities': entities,
            'suggestions': suggestions,
            'powered_by': 'Triventa Tech Ltd - Advanced AI Solutions'
        }
    
    def _get_product_search_response(self, entities: Dict, products: List[Dict]) -> str:
        """Generate product search response"""
        if not products:
            return "I'd be happy to help you find products! What type of electronics are you looking for? We have laptops, smartphones, tablets, monitors, and accessories."
        
        category = entities.get('product_category', [None])[0]
        if category:
            filtered = [p for p in products if category in p.get('category', '').lower()]
            if filtered:
                product_list = '\n'.join([f"• **{p['name']}** - ${p['price']}" for p in filtered[:5]])
                return f"Here are our {category}s:\n\n{product_list}\n\nWould you like more details on any of these?"
        
        return "I found several great products! Would you like to see laptops, smartphones, tablets, or other electronics?"
    
    def _get_recommendation_response(self, entities: Dict, products: List[Dict]) -> str:
        """Generate personalized recommendation"""
        if not products:
            return "I'd love to recommend something! What's your budget and what will you use it for? (gaming, work, creative tasks, etc.)"
        
        price_entity = entities.get('price', [])
        if price_entity and products:
            # Filter by price
            top_products = sorted(products, key=lambda x: x.get('rating', 0), reverse=True)[:3]
            product_list = '\n'.join([f"• **{p['name']}** - ${p['price']} ⭐ {p.get('rating', 0)}" for p in top_products])
            return f"Based on ratings and value, I recommend:\n\n{product_list}\n\nAll of these are excellent choices!"
        
        return "I can recommend the perfect product! What's your budget range and primary use case?"
    
    def _get_price_response(self, entities: Dict, products: List[Dict]) -> str:
        """Generate price-related response"""
        price_entity = entities.get('price', [])
        if price_entity and products:
            max_price = float(price_entity[0].replace('$', '').replace(',', ''))
            affordable = [p for p in products if p.get('price', 99999) <= max_price]
            if affordable:
                product_list = '\n'.join([f"• **{p['name']}** - ${p['price']}" for p in affordable[:5]])
                return f"Here are great options under ${max_price}:\n\n{product_list}"
        
        return "Our products range from $99 to $2,499. We have options for every budget! What's your price range?"
    
    def _generate_smart_suggestions(self, intent: str, entities: Dict) -> List[str]:
        """Generate contextual quick-reply suggestions"""
        suggestions_map = {
            'greeting': ["Browse Products", "Best Deals", "Talk to Expert"],
            'product_search': ["Show All", "Filter by Price", "Top Rated"],
            'product_recommendation': ["Under $500", "Under $1000", "Premium"],
            'price_inquiry': ["Budget Options", "Mid-Range", "High-End"],
            'comparison': ["Compare Specs", "Price Comparison", "Reviews"],
            'specifications': ["View Details", "Compare Models", "Add to Cart"],
            'availability': ["Check Stock", "Order Now", "Track Order"],
            'shipping': ["Shipping Rates", "Delivery Time", "Track Package"],
            'payment': ["Payment Methods", "Secure Checkout", "Need Help?"],
            'return_policy': ["Return Process", "Warranty Info", "Contact Support"],
            'human_handoff': ["Call Now", "Email Support", "Continue with AI"],
            'help': ["Product Search", "Recommendations", "My Cart"],
            'about_company': ["View Products", "Chatbot Services", "Contact Triventa"]
        }
        
        return suggestions_map.get(intent, ["Browse Products", "Get Help", "Contact Us"])
    
    def process_message(self, message: str, products: List[Dict] = None, 
                       user_id: str = None) -> Dict:
        """
        Main processing method - analyzes message and generates intelligent response
        """
        # Analyze intent
        intent, intent_confidence = self.analyze_intent(message)
        
        # Extract entities
        entities = self.extract_entities(message)
        
        # Analyze sentiment
        sentiment, sentiment_confidence = self.analyze_sentiment(message)
        
        # Generate response
        result = self.get_context_aware_response(
            intent, entities, sentiment, message, products
        )
        
        # Add confidence scores
        result['confidence'] = {
            'intent': round(intent_confidence, 2),
            'sentiment': round(sentiment_confidence, 2)
        }
        
        # Store in session context
        if user_id:
            if user_id not in self.user_sessions:
                self.user_sessions[user_id] = []
            self.user_sessions[user_id].append({
                'timestamp': datetime.now().isoformat(),
                'message': message,
                'intent': intent,
                'sentiment': sentiment
            })
        
        return result


# Initialize global chatbot instance
triventa_chatbot = TriventaChatbot()
