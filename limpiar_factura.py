"""
Script para limpiar facturas parciales
"""
from app import app, db
from models.database_models import Invoice

def limpiar_facturas_parciales():
    """Eliminar facturas sin PDF (parciales)"""
    with app.app_context():
        # Buscar facturas sin PDF
        facturas_parciales = Invoice.query.filter(
            (Invoice.pdf_path == None) | (Invoice.pdf_path == '')
        ).all()
        
        if not facturas_parciales:
            print("✅ No hay facturas parciales para limpiar")
            return
        
        print(f"🔍 Encontradas {len(facturas_parciales)} facturas parciales:")
        for factura in facturas_parciales:
            print(f"  - ID: {factura.id}, Orden: {factura.order_id}, Folio: {factura.folio}")
        
        respuesta = input("\n¿Eliminar estas facturas? (s/n): ")
        
        if respuesta.lower() == 's':
            for factura in facturas_parciales:
                db.session.delete(factura)
            
            db.session.commit()
            print(f"\n✅ {len(facturas_parciales)} facturas parciales eliminadas exitosamente")
        else:
            print("\n❌ Operación cancelada")

if __name__ == '__main__':
    print("=" * 60)
    print("LIMPIAR FACTURAS PARCIALES")
    print("=" * 60)
    print()
    limpiar_facturas_parciales()
