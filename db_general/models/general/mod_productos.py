from django.db import models 
#from django.utils import timezone

#modelo de producto
class ProductoVenta(models.Model):
    id = models.AutoField( primary_key=True , db_column='prd_id' )
    state = models.BooleanField( 'Estado', default=True , db_column='prd_state' )
    name = models.CharField('nombre',max_length=50 ,null=False ,blank=False, unique=True , db_column='prd_name' )
    observation = models.TextField( 'Observaciones' ,max_length=200, null=True, blank=True , db_column='prd_observation' )
    date = models.DateField('fecha', auto_now= False,auto_now_add=True , db_column='prd_date'  )
    date_hour = models.DateTimeField('fecha',  auto_now_add=True , db_column='prd_dateh'  )

    class Meta:
        verbose_name = 'Productov'
        verbose_name_plural = 'Productos'

    def __str__(self):
        return  f'Producto {self.name} - {self.date} - {self.date_hour} %'
