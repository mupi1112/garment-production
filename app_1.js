// Application Data Structure
class GarmentProductionApp {
    constructor() {
        this.currentUser = null;
        this.currentView = 'dashboard';
        this.charts = {};
        
        // Initialize data
        this.initializeData();
        
        // Bind events
        this.bindEvents();
        
        // Check if user is already logged in
        this.checkAuthentication();
    }

    initializeData() {
        // Sample data from the provided JSON
        this.users = [
            { id: 1, username: 'admin', email: 'admin@company.com', password: 'admin123', role: 'Admin', created_at: new Date() },
            { id: 2, username: 'manager', email: 'manager@company.com', password: 'manager123', role: 'Manager', created_at: new Date() },
            { id: 3, username: 'worker1', email: 'worker1@company.com', password: 'worker123', role: 'Worker', created_at: new Date() },
            { id: 4, username: 'qc_inspector', email: 'qc@company.com', password: 'qc123', role: 'QC Inspector', created_at: new Date() }
        ];

        this.customers = [
            { id: 1, name: 'Fashion House Ltd', email: 'orders@fashionhouse.com', phone: '+1234567890', address: '123 Fashion St', created_at: new Date() },
            { id: 2, name: 'Retail Chain Inc', email: 'procurement@retailchain.com', phone: '+1234567891', address: '456 Retail Ave', created_at: new Date() }
        ];

        this.materials = [
            { id: 1, name: 'Cotton Fabric', quantity: 500, unit: 'meters', reorder_level: 100, cost_per_unit: 5.50, supplier: 'Textile Co' },
            { id: 2, name: 'Polyester Thread', quantity: 50, unit: 'rolls', reorder_level: 10, cost_per_unit: 2.25, supplier: 'Thread Ltd' },
            { id: 3, name: 'Buttons', quantity: 1000, unit: 'pieces', reorder_level: 200, cost_per_unit: 0.15, supplier: 'Button Factory' },
            { id: 4, name: 'Zippers', quantity: 45, unit: 'pieces', reorder_level: 50, cost_per_unit: 1.25, supplier: 'Zipper Co' }
        ];

        this.workers = [
            { id: 1, name: 'John Smith', role: 'Cutter', shift: 'Morning', email: 'john@company.com', phone: '+1234567892', hire_date: new Date('2023-01-15'), status: 'Active' },
            { id: 2, name: 'Jane Doe', role: 'Tailor', shift: 'Afternoon', email: 'jane@company.com', phone: '+1234567893', hire_date: new Date('2023-02-20'), status: 'Active' },
            { id: 3, name: 'Mike Wilson', role: 'QC Inspector', shift: 'Morning', email: 'mike@company.com', phone: '+1234567894', hire_date: new Date('2023-03-10'), status: 'Active' }
        ];

        this.orders = [
            { id: 1, customer_id: 1, order_date: new Date('2024-01-15'), delivery_date: new Date('2024-02-15'), status: 'In Production', total_amount: 2500, created_at: new Date() },
            { id: 2, customer_id: 2, order_date: new Date('2024-01-20'), delivery_date: new Date('2024-02-20'), status: 'Completed', total_amount: 1800, created_at: new Date() },
            { id: 3, customer_id: 1, order_date: new Date('2024-01-25'), delivery_date: new Date('2024-02-25'), status: 'Pending', total_amount: 3200, created_at: new Date() }
        ];

        this.production = [
            { id: 1, order_id: 1, garment_type: 'T-Shirt', quantity: 100, start_date: new Date('2024-01-16'), end_date: null, status: 'In Progress', assigned_worker_id: 2 },
            { id: 2, order_id: 2, garment_type: 'Shirt', quantity: 50, start_date: new Date('2024-01-21'), end_date: new Date('2024-02-10'), status: 'Completed', assigned_worker_id: 1 },
            { id: 3, order_id: 3, garment_type: 'Trousers', quantity: 75, start_date: null, end_date: null, status: 'Not Started', assigned_worker_id: 2 }
        ];

        this.qualityControl = [
            { id: 1, production_id: 1, defect_count: 3, qc_status: 'Pass', checked_by: 3, check_date: new Date(), remarks: 'Minor defects, acceptable quality' },
            { id: 2, production_id: 2, defect_count: 0, qc_status: 'Pass', checked_by: 3, check_date: new Date('2024-02-10'), remarks: 'Perfect quality' }
        ];

        this.notifications = [
            { id: 1, user_id: 1, message: 'Low stock alert for Zippers', type: 'warning', is_read: false, created_at: new Date() },
            { id: 2, user_id: 2, message: 'New order #3 created', type: 'info', is_read: false, created_at: new Date() },
            { id: 3, user_id: 1, message: 'Production #1 quality check passed', type: 'success', is_read: false, created_at: new Date() }
        ];

        // Reference data
        this.garmentTypes = ['T-Shirt', 'Shirt', 'Trousers', 'Jacket', 'Dress', 'Skirt'];
        this.orderStatuses = ['Pending', 'In Production', 'Quality Check', 'Completed', 'Shipped', 'Delivered'];
        this.productionStatuses = ['Not Started', 'In Progress', 'Completed', 'On Hold'];
        this.qcStatuses = ['Pass', 'Fail', 'Rework Needed'];
        this.workerRoles = ['Cutter', 'Tailor', 'Stitcher', 'QC Inspector', 'Supervisor', 'Finisher'];
    }

    bindEvents() {
        // Login form
        const loginForm = document.getElementById('loginForm');
        if (loginForm) {
            loginForm.addEventListener('submit', (e) => this.handleLogin(e));
        }
        
        // Logout button
        const logoutBtn = document.getElementById('logoutBtn');
        if (logoutBtn) {
            logoutBtn.addEventListener('click', () => this.handleLogout());
        }
        
        // Sidebar toggle
        const sidebarToggle = document.getElementById('sidebarToggle');
        if (sidebarToggle) {
            sidebarToggle.addEventListener('click', () => this.toggleSidebar());
        }
        
        // Navigation items
        document.querySelectorAll('.nav-item').forEach(item => {
            item.addEventListener('click', () => this.switchView(item.dataset.view));
        });
        
        // Modal close
        const closeModal = document.getElementById('closeModal');
        if (closeModal) {
            closeModal.addEventListener('click', () => this.closeModal());
        }
        
        const modalContainer = document.getElementById('modalContainer');
        if (modalContainer) {
            modalContainer.addEventListener('click', (e) => {
                if (e.target.id === 'modalContainer') this.closeModal();
            });
        }
        
        // Add buttons
        this.bindAddButtons();
        
        // Notification bell
        const notificationBell = document.querySelector('.notification-bell');
        if (notificationBell) {
            notificationBell.addEventListener('click', () => this.switchView('notifications'));
        }
        
        // Mark all notifications as read
        const markAllReadBtn = document.getElementById('markAllReadBtn');
        if (markAllReadBtn) {
            markAllReadBtn.addEventListener('click', () => this.markAllNotificationsRead());
        }
    }

    bindAddButtons() {
        const buttons = {
            'addOrderBtn': () => this.showOrderModal(),
            'addCustomerBtn': () => this.showCustomerModal(),
            'addMaterialBtn': () => this.showMaterialModal(),
            'addWorkerBtn': () => this.showWorkerModal(),
            'addProductionBtn': () => this.showProductionModal(),
            'addQCBtn': () => this.showQCModal()
        };
        
        Object.entries(buttons).forEach(([id, handler]) => {
            const btn = document.getElementById(id);
            if (btn) btn.addEventListener('click', handler);
        });
    }

    checkAuthentication() {
        // For demo purposes, show login screen
        this.showLoginScreen();
    }

    handleLogin(e) {
        e.preventDefault();
        const username = document.getElementById('username').value.trim();
        const password = document.getElementById('password').value.trim();
        
        console.log('Login attempt:', username, password); // Debug log
        
        const user = this.users.find(u => u.username === username && u.password === password);
        
        if (user) {
            console.log('User found:', user); // Debug log
            this.currentUser = user;
            
            // Use setTimeout to ensure DOM is ready
            setTimeout(() => {
                this.showMainApp();
                this.showAlert('Login successful!', 'success');
            }, 100);
        } else {
            console.log('Invalid credentials'); // Debug log
            this.showAlert('Invalid credentials!', 'error');
        }
    }

    handleLogout() {
        this.currentUser = null;
        this.showLoginScreen();
        this.showAlert('Logged out successfully!', 'info');
    }

    showLoginScreen() {
        console.log('Showing login screen'); // Debug log
        const loginScreen = document.getElementById('loginScreen');
        const mainApp = document.getElementById('mainApp');
        
        if (loginScreen) {
            loginScreen.style.display = 'flex';
            loginScreen.classList.remove('hidden');
        }
        if (mainApp) {
            mainApp.style.display = 'none';
            mainApp.classList.add('hidden');
        }
    }

    showMainApp() {
        console.log('Showing main app'); // Debug log
        const loginScreen = document.getElementById('loginScreen');
        const mainApp = document.getElementById('mainApp');
        
        if (loginScreen) {
            loginScreen.style.display = 'none';
            loginScreen.classList.add('hidden');
        }
        if (mainApp) {
            mainApp.style.display = 'grid';
            mainApp.classList.remove('hidden');
        }
        
        // Set role-based visibility
        document.body.setAttribute('data-role', this.currentUser.role);
        
        // Update user display
        const currentUserElement = document.getElementById('currentUser');
        if (currentUserElement) {
            currentUserElement.textContent = `${this.currentUser.username} (${this.currentUser.role})`;
        }
        
        // Switch to dashboard and update notifications
        this.switchView('dashboard');
        this.updateNotificationCount();
    }

    toggleSidebar() {
        const sidebar = document.getElementById('sidebar');
        if (sidebar) {
            sidebar.classList.toggle('open');
        }
    }

    switchView(viewName) {
        console.log('Switching to view:', viewName); // Debug log
        
        // Hide all views
        document.querySelectorAll('.view').forEach(view => {
            view.classList.remove('active');
        });
        
        // Remove active from nav items
        document.querySelectorAll('.nav-item').forEach(item => {
            item.classList.remove('active');
        });
        
        // Show selected view
        const targetView = document.getElementById(`${viewName}View`);
        if (targetView) {
            targetView.classList.add('active');
        }
        
        // Highlight nav item
        const navItem = document.querySelector(`[data-view="${viewName}"]`);
        if (navItem) {
            navItem.classList.add('active');
        }
        
        this.currentView = viewName;
        
        // Load view data
        this.loadViewData(viewName);
        
        // Close sidebar on mobile
        if (window.innerWidth <= 768) {
            const sidebar = document.getElementById('sidebar');
            if (sidebar) {
                sidebar.classList.remove('open');
            }
        }
    }

    loadViewData(viewName) {
        switch (viewName) {
            case 'dashboard':
                this.loadDashboard();
                break;
            case 'orders':
                this.loadOrdersTable();
                break;
            case 'customers':
                this.loadCustomersTable();
                break;
            case 'materials':
                this.loadMaterialsTable();
                break;
            case 'workers':
                this.loadWorkersTable();
                break;
            case 'production':
                this.loadProductionTable();
                break;
            case 'quality':
                this.loadQualityTable();
                break;
            case 'notifications':
                this.loadNotifications();
                break;
        }
    }

    loadDashboard() {
        // Update stats
        const totalOrdersElement = document.getElementById('totalOrders');
        const activeProductionElement = document.getElementById('activeProduction');
        const totalWorkersElement = document.getElementById('totalWorkers');
        const lowStockElement = document.getElementById('lowStock');
        
        if (totalOrdersElement) totalOrdersElement.textContent = this.orders.length;
        if (activeProductionElement) activeProductionElement.textContent = this.production.filter(p => p.status === 'In Progress').length;
        if (totalWorkersElement) totalWorkersElement.textContent = this.workers.filter(w => w.status === 'Active').length;
        if (lowStockElement) lowStockElement.textContent = this.materials.filter(m => m.quantity <= m.reorder_level).length;
        
        // Load charts with delay to ensure elements are visible
        setTimeout(() => this.loadCharts(), 100);
    }

    loadCharts() {
        // Production Status Chart
        const productionCanvas = document.getElementById('productionChart');
        if (productionCanvas) {
            const productionCtx = productionCanvas.getContext('2d');
            const productionData = this.production.reduce((acc, p) => {
                acc[p.status] = (acc[p.status] || 0) + 1;
                return acc;
            }, {});
            
            if (this.charts.production) {
                this.charts.production.destroy();
            }
            
            this.charts.production = new Chart(productionCtx, {
                type: 'doughnut',
                data: {
                    labels: Object.keys(productionData),
                    datasets: [{
                        data: Object.values(productionData),
                        backgroundColor: ['#1FB8CD', '#FFC185', '#B4413C', '#ECEBD5']
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: {
                            position: 'bottom'
                        }
                    }
                }
            });
        }
        
        // Quality Control Chart
        const qualityCanvas = document.getElementById('qualityChart');
        if (qualityCanvas) {
            const qualityCtx = qualityCanvas.getContext('2d');
            const qualityData = this.qualityControl.reduce((acc, qc) => {
                acc[qc.qc_status] = (acc[qc.qc_status] || 0) + 1;
                return acc;
            }, {});
            
            if (this.charts.quality) {
                this.charts.quality.destroy();
            }
            
            this.charts.quality = new Chart(qualityCtx, {
                type: 'bar',
                data: {
                    labels: Object.keys(qualityData),
                    datasets: [{
                        label: 'QC Results',
                        data: Object.values(qualityData),
                        backgroundColor: ['#5D878F', '#DB4545', '#D2BA4C']
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    scales: {
                        y: {
                            beginAtZero: true
                        }
                    }
                }
            });
        }
    }

    loadOrdersTable() {
        const tbody = document.getElementById('ordersTableBody');
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        this.orders.forEach(order => {
            const customer = this.customers.find(c => c.id === order.customer_id);
            const row = `
                <tr>
                    <td>${order.id}</td>
                    <td>${customer ? customer.name : 'Unknown'}</td>
                    <td>${this.formatDate(order.order_date)}</td>
                    <td>${this.formatDate(order.delivery_date)}</td>
                    <td><span class="status-badge status-badge--${this.getStatusClass(order.status)}">${order.status}</span></td>
                    <td>$${order.total_amount}</td>
                    <td>
                        <div class="action-buttons">
                            <button class="btn btn--edit btn-icon" onclick="app.editOrder(${order.id})">
                                <i class="fas fa-edit"></i>
                            </button>
                            <button class="btn btn--delete btn-icon" onclick="app.deleteOrder(${order.id})">
                                <i class="fas fa-trash"></i>
                            </button>
                        </div>
                    </td>
                </tr>
            `;
            tbody.innerHTML += row;
        });
    }

    loadCustomersTable() {
        const tbody = document.getElementById('customersTableBody');
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        this.customers.forEach(customer => {
            const row = `
                <tr>
                    <td>${customer.id}</td>
                    <td>${customer.name}</td>
                    <td>${customer.email}</td>
                    <td>${customer.phone}</td>
                    <td>
                        <div class="action-buttons">
                            <button class="btn btn--edit btn-icon" onclick="app.editCustomer(${customer.id})">
                                <i class="fas fa-edit"></i>
                            </button>
                            <button class="btn btn--delete btn-icon" onclick="app.deleteCustomer(${customer.id})">
                                <i class="fas fa-trash"></i>
                            </button>
                        </div>
                    </td>
                </tr>
            `;
            tbody.innerHTML += row;
        });
    }

    loadMaterialsTable() {
        const tbody = document.getElementById('materialsTableBody');
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        this.materials.forEach(material => {
            const isLowStock = material.quantity <= material.reorder_level;
            const row = `
                <tr>
                    <td>${material.id}</td>
                    <td>${material.name}</td>
                    <td>${material.quantity}</td>
                    <td>${material.unit}</td>
                    <td>${material.reorder_level}</td>
                    <td>$${material.cost_per_unit}</td>
                    <td><span class="status-badge status-badge--${isLowStock ? 'low-stock' : 'in-stock'}">${isLowStock ? 'Low Stock' : 'In Stock'}</span></td>
                    <td>
                        <div class="action-buttons">
                            <button class="btn btn--edit btn-icon" onclick="app.editMaterial(${material.id})">
                                <i class="fas fa-edit"></i>
                            </button>
                            <button class="btn btn--delete btn-icon" onclick="app.deleteMaterial(${material.id})">
                                <i class="fas fa-trash"></i>
                            </button>
                        </div>
                    </td>
                </tr>
            `;
            tbody.innerHTML += row;
        });
    }

    loadWorkersTable() {
        const tbody = document.getElementById('workersTableBody');
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        this.workers.forEach(worker => {
            const row = `
                <tr>
                    <td>${worker.id}</td>
                    <td>${worker.name}</td>
                    <td>${worker.role}</td>
                    <td>${worker.shift}</td>
                    <td>${worker.email}</td>
                    <td><span class="status-badge status-badge--${worker.status === 'Active' ? 'completed' : 'pending'}">${worker.status}</span></td>
                    <td>
                        <div class="action-buttons">
                            <button class="btn btn--edit btn-icon" onclick="app.editWorker(${worker.id})">
                                <i class="fas fa-edit"></i>
                            </button>
                            <button class="btn btn--delete btn-icon" onclick="app.deleteWorker(${worker.id})">
                                <i class="fas fa-trash"></i>
                            </button>
                        </div>
                    </td>
                </tr>
            `;
            tbody.innerHTML += row;
        });
    }

    loadProductionTable() {
        const tbody = document.getElementById('productionTableBody');
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        this.production.forEach(prod => {
            const worker = this.workers.find(w => w.id === prod.assigned_worker_id);
            const progress = this.calculateProgress(prod.status);
            const canEdit = this.currentUser.role === 'Admin' || this.currentUser.role === 'Manager' || 
                           (this.currentUser.role === 'Worker' && prod.assigned_worker_id === this.currentUser.id);
            
            const row = `
                <tr>
                    <td>${prod.id}</td>
                    <td>${prod.order_id}</td>
                    <td>${prod.garment_type}</td>
                    <td>${prod.quantity}</td>
                    <td>${worker ? worker.name : 'Unassigned'}</td>
                    <td><span class="status-badge status-badge--${this.getStatusClass(prod.status)}">${prod.status}</span></td>
                    <td>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: ${progress}%"></div>
                        </div>
                        <small>${progress}%</small>
                    </td>
                    <td>
                        <div class="action-buttons">
                            ${canEdit ? `<button class="btn btn--edit btn-icon" onclick="app.editProduction(${prod.id})">
                                <i class="fas fa-edit"></i>
                            </button>` : ''}
                            <button class="btn btn--delete btn-icon admin-only manager-only" onclick="app.deleteProduction(${prod.id})">
                                <i class="fas fa-trash"></i>
                            </button>
                        </div>
                    </td>
                </tr>
            `;
            tbody.innerHTML += row;
        });
    }

    loadQualityTable() {
        const tbody = document.getElementById('qualityTableBody');
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        this.qualityControl.forEach(qc => {
            const checker = this.users.find(u => u.id === qc.checked_by);
            const row = `
                <tr>
                    <td>${qc.id}</td>
                    <td>${qc.production_id}</td>
                    <td>${qc.defect_count}</td>
                    <td><span class="status-badge status-badge--${this.getQCStatusClass(qc.qc_status)}">${qc.qc_status}</span></td>
                    <td>${checker ? checker.username : 'Unknown'}</td>
                    <td>${this.formatDate(qc.check_date)}</td>
                    <td>${qc.remarks}</td>
                    <td>
                        <div class="action-buttons">
                            <button class="btn btn--edit btn-icon" onclick="app.editQC(${qc.id})">
                                <i class="fas fa-edit"></i>
                            </button>
                            <button class="btn btn--delete btn-icon" onclick="app.deleteQC(${qc.id})">
                                <i class="fas fa-trash"></i>
                            </button>
                        </div>
                    </td>
                </tr>
            `;
            tbody.innerHTML += row;
        });
    }

    loadNotifications() {
        const container = document.getElementById('notificationsList');
        if (!container) return;
        
        container.innerHTML = '';
        
        const userNotifications = this.notifications.filter(n => 
            n.user_id === this.currentUser.id || this.currentUser.role === 'Admin'
        ).sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
        
        userNotifications.forEach(notification => {
            const div = document.createElement('div');
            div.className = `notification-item ${!notification.is_read ? 'unread' : ''}`;
            div.innerHTML = `
                <div class="notification-icon notification-icon--${notification.type}">
                    <i class="fas fa-${this.getNotificationIcon(notification.type)}"></i>
                </div>
                <div class="notification-content">
                    <h4>${this.getNotificationTitle(notification.type)}</h4>
                    <p>${notification.message}</p>
                    <div class="notification-time">${this.formatDate(notification.created_at)}</div>
                </div>
            `;
            
            if (!notification.is_read) {
                div.addEventListener('click', () => this.markNotificationRead(notification.id));
            }
            
            container.appendChild(div);
        });
    }

    // Modal methods
    showOrderModal(orderId = null) {
        const isEdit = orderId !== null;
        const order = isEdit ? this.orders.find(o => o.id === orderId) : null;
        
        document.getElementById('modalTitle').textContent = isEdit ? 'Edit Order' : 'Add New Order';
        
        const customerOptions = this.customers.map(c => 
            `<option value="${c.id}" ${order && order.customer_id === c.id ? 'selected' : ''}>${c.name}</option>`
        ).join('');
        
        const statusOptions = this.orderStatuses.map(s => 
            `<option value="${s}" ${order && order.status === s ? 'selected' : ''}>${s}</option>`
        ).join('');
        
        document.getElementById('modalBody').innerHTML = `
            <form id="orderForm" class="form-grid">
                <div class="form-group">
                    <label class="form-label">Customer</label>
                    <select class="form-control" name="customer_id" required>
                        <option value="">Select Customer</option>
                        ${customerOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Order Date</label>
                    <input type="date" class="form-control" name="order_date" 
                           value="${order ? this.formatDateInput(order.order_date) : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Delivery Date</label>
                    <input type="date" class="form-control" name="delivery_date" 
                           value="${order ? this.formatDateInput(order.delivery_date) : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Status</label>
                    <select class="form-control" name="status" required>
                        ${statusOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Total Amount ($)</label>
                    <input type="number" class="form-control" name="total_amount" step="0.01" 
                           value="${order ? order.total_amount : ''}" required>
                </div>
            </form>
            <div class="form-actions">
                <button type="button" class="btn btn--outline" onclick="app.closeModal()">Cancel</button>
                <button type="submit" form="orderForm" class="btn btn--primary">${isEdit ? 'Update' : 'Create'} Order</button>
            </div>
        `;
        
        document.getElementById('orderForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveOrder(new FormData(e.target), orderId);
        });
        
        this.openModal();
    }

    showCustomerModal(customerId = null) {
        const isEdit = customerId !== null;
        const customer = isEdit ? this.customers.find(c => c.id === customerId) : null;
        
        document.getElementById('modalTitle').textContent = isEdit ? 'Edit Customer' : 'Add New Customer';
        document.getElementById('modalBody').innerHTML = `
            <form id="customerForm" class="form-grid">
                <div class="form-group">
                    <label class="form-label">Name</label>
                    <input type="text" class="form-control" name="name" 
                           value="${customer ? customer.name : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Email</label>
                    <input type="email" class="form-control" name="email" 
                           value="${customer ? customer.email : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Phone</label>
                    <input type="tel" class="form-control" name="phone" 
                           value="${customer ? customer.phone : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Address</label>
                    <textarea class="form-control" name="address" rows="3" required>${customer ? customer.address : ''}</textarea>
                </div>
            </form>
            <div class="form-actions">
                <button type="button" class="btn btn--outline" onclick="app.closeModal()">Cancel</button>
                <button type="submit" form="customerForm" class="btn btn--primary">${isEdit ? 'Update' : 'Create'} Customer</button>
            </div>
        `;
        
        document.getElementById('customerForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveCustomer(new FormData(e.target), customerId);
        });
        
        this.openModal();
    }

    showMaterialModal(materialId = null) {
        const isEdit = materialId !== null;
        const material = isEdit ? this.materials.find(m => m.id === materialId) : null;
        
        document.getElementById('modalTitle').textContent = isEdit ? 'Edit Material' : 'Add New Material';
        document.getElementById('modalBody').innerHTML = `
            <form id="materialForm" class="form-grid">
                <div class="form-group">
                    <label class="form-label">Name</label>
                    <input type="text" class="form-control" name="name" 
                           value="${material ? material.name : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Quantity</label>
                    <input type="number" class="form-control" name="quantity" 
                           value="${material ? material.quantity : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Unit</label>
                    <input type="text" class="form-control" name="unit" 
                           value="${material ? material.unit : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Reorder Level</label>
                    <input type="number" class="form-control" name="reorder_level" 
                           value="${material ? material.reorder_level : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Cost per Unit ($)</label>
                    <input type="number" class="form-control" name="cost_per_unit" step="0.01" 
                           value="${material ? material.cost_per_unit : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Supplier</label>
                    <input type="text" class="form-control" name="supplier" 
                           value="${material ? material.supplier : ''}" required>
                </div>
            </form>
            <div class="form-actions">
                <button type="button" class="btn btn--outline" onclick="app.closeModal()">Cancel</button>
                <button type="submit" form="materialForm" class="btn btn--primary">${isEdit ? 'Update' : 'Create'} Material</button>
            </div>
        `;
        
        document.getElementById('materialForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveMaterial(new FormData(e.target), materialId);
        });
        
        this.openModal();
    }

    showWorkerModal(workerId = null) {
        const isEdit = workerId !== null;
        const worker = isEdit ? this.workers.find(w => w.id === workerId) : null;
        
        document.getElementById('modalTitle').textContent = isEdit ? 'Edit Worker' : 'Add New Worker';
        
        const roleOptions = this.workerRoles.map(r => 
            `<option value="${r}" ${worker && worker.role === r ? 'selected' : ''}>${r}</option>`
        ).join('');
        
        document.getElementById('modalBody').innerHTML = `
            <form id="workerForm" class="form-grid">
                <div class="form-group">
                    <label class="form-label">Name</label>
                    <input type="text" class="form-control" name="name" 
                           value="${worker ? worker.name : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Role</label>
                    <select class="form-control" name="role" required>
                        <option value="">Select Role</option>
                        ${roleOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Shift</label>
                    <select class="form-control" name="shift" required>
                        <option value="">Select Shift</option>
                        <option value="Morning" ${worker && worker.shift === 'Morning' ? 'selected' : ''}>Morning</option>
                        <option value="Afternoon" ${worker && worker.shift === 'Afternoon' ? 'selected' : ''}>Afternoon</option>
                        <option value="Evening" ${worker && worker.shift === 'Evening' ? 'selected' : ''}>Evening</option>
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Email</label>
                    <input type="email" class="form-control" name="email" 
                           value="${worker ? worker.email : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Phone</label>
                    <input type="tel" class="form-control" name="phone" 
                           value="${worker ? worker.phone : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Status</label>
                    <select class="form-control" name="status" required>
                        <option value="Active" ${worker && worker.status === 'Active' ? 'selected' : ''}>Active</option>
                        <option value="Inactive" ${worker && worker.status === 'Inactive' ? 'selected' : ''}>Inactive</option>
                    </select>
                </div>
            </form>
            <div class="form-actions">
                <button type="button" class="btn btn--outline" onclick="app.closeModal()">Cancel</button>
                <button type="submit" form="workerForm" class="btn btn--primary">${isEdit ? 'Update' : 'Create'} Worker</button>
            </div>
        `;
        
        document.getElementById('workerForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveWorker(new FormData(e.target), workerId);
        });
        
        this.openModal();
    }

    showProductionModal(productionId = null) {
        const isEdit = productionId !== null;
        const production = isEdit ? this.production.find(p => p.id === productionId) : null;
        
        document.getElementById('modalTitle').textContent = isEdit ? 'Edit Production' : 'Add New Production';
        
        const orderOptions = this.orders.map(o => 
            `<option value="${o.id}" ${production && production.order_id === o.id ? 'selected' : ''}>Order #${o.id}</option>`
        ).join('');
        
        const garmentOptions = this.garmentTypes.map(g => 
            `<option value="${g}" ${production && production.garment_type === g ? 'selected' : ''}>${g}</option>`
        ).join('');
        
        const workerOptions = this.workers.filter(w => w.status === 'Active').map(w => 
            `<option value="${w.id}" ${production && production.assigned_worker_id === w.id ? 'selected' : ''}>${w.name}</option>`
        ).join('');
        
        const statusOptions = this.productionStatuses.map(s => 
            `<option value="${s}" ${production && production.status === s ? 'selected' : ''}>${s}</option>`
        ).join('');
        
        document.getElementById('modalBody').innerHTML = `
            <form id="productionForm" class="form-grid">
                <div class="form-group">
                    <label class="form-label">Order</label>
                    <select class="form-control" name="order_id" required>
                        <option value="">Select Order</option>
                        ${orderOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Garment Type</label>
                    <select class="form-control" name="garment_type" required>
                        <option value="">Select Type</option>
                        ${garmentOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Quantity</label>
                    <input type="number" class="form-control" name="quantity" 
                           value="${production ? production.quantity : ''}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Assigned Worker</label>
                    <select class="form-control" name="assigned_worker_id" required>
                        <option value="">Select Worker</option>
                        ${workerOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Status</label>
                    <select class="form-control" name="status" required>
                        ${statusOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Start Date</label>
                    <input type="date" class="form-control" name="start_date" 
                           value="${production && production.start_date ? this.formatDateInput(production.start_date) : ''}">
                </div>
            </form>
            <div class="form-actions">
                <button type="button" class="btn btn--outline" onclick="app.closeModal()">Cancel</button>
                <button type="submit" form="productionForm" class="btn btn--primary">${isEdit ? 'Update' : 'Create'} Production</button>
            </div>
        `;
        
        document.getElementById('productionForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveProduction(new FormData(e.target), productionId);
        });
        
        this.openModal();
    }

    showQCModal(qcId = null) {
        const isEdit = qcId !== null;
        const qc = isEdit ? this.qualityControl.find(q => q.id === qcId) : null;
        
        document.getElementById('modalTitle').textContent = isEdit ? 'Edit QC Record' : 'Add New QC Record';
        
        const productionOptions = this.production.map(p => 
            `<option value="${p.id}" ${qc && qc.production_id === p.id ? 'selected' : ''}>Production #${p.id} - ${p.garment_type}</option>`
        ).join('');
        
        const statusOptions = this.qcStatuses.map(s => 
            `<option value="${s}" ${qc && qc.qc_status === s ? 'selected' : ''}>${s}</option>`
        ).join('');
        
        document.getElementById('modalBody').innerHTML = `
            <form id="qcForm" class="form-grid">
                <div class="form-group">
                    <label class="form-label">Production</label>
                    <select class="form-control" name="production_id" required>
                        <option value="">Select Production</option>
                        ${productionOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Defect Count</label>
                    <input type="number" class="form-control" name="defect_count" min="0" 
                           value="${qc ? qc.defect_count : '0'}" required>
                </div>
                <div class="form-group">
                    <label class="form-label">QC Status</label>
                    <select class="form-control" name="qc_status" required>
                        ${statusOptions}
                    </select>
                </div>
                <div class="form-group">
                    <label class="form-label">Remarks</label>
                    <textarea class="form-control" name="remarks" rows="3" required>${qc ? qc.remarks : ''}</textarea>
                </div>
            </form>
            <div class="form-actions">
                <button type="button" class="btn btn--outline" onclick="app.closeModal()">Cancel</button>
                <button type="submit" form="qcForm" class="btn btn--primary">${isEdit ? 'Update' : 'Create'} QC Record</button>
            </div>
        `;
        
        document.getElementById('qcForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveQC(new FormData(e.target), qcId);
        });
        
        this.openModal();
    }

    // Save methods
    saveOrder(formData, orderId) {
        const data = Object.fromEntries(formData);
        
        if (orderId) {
            const index = this.orders.findIndex(o => o.id === orderId);
            this.orders[index] = { ...this.orders[index], ...data, customer_id: parseInt(data.customer_id), total_amount: parseFloat(data.total_amount), order_date: new Date(data.order_date), delivery_date: new Date(data.delivery_date) };
            this.showAlert('Order updated successfully!', 'success');
        } else {
            const newOrder = {
                id: Math.max(...this.orders.map(o => o.id)) + 1,
                ...data,
                customer_id: parseInt(data.customer_id),
                total_amount: parseFloat(data.total_amount),
                order_date: new Date(data.order_date),
                delivery_date: new Date(data.delivery_date),
                created_at: new Date()
            };
            this.orders.push(newOrder);
            this.addNotification(`New order #${newOrder.id} created`, 'info');
            this.showAlert('Order created successfully!', 'success');
        }
        
        this.closeModal();
        this.loadOrdersTable();
        this.loadDashboard();
    }

    saveCustomer(formData, customerId) {
        const data = Object.fromEntries(formData);
        
        if (customerId) {
            const index = this.customers.findIndex(c => c.id === customerId);
            this.customers[index] = { ...this.customers[index], ...data };
            this.showAlert('Customer updated successfully!', 'success');
        } else {
            const newCustomer = {
                id: Math.max(...this.customers.map(c => c.id)) + 1,
                ...data,
                created_at: new Date()
            };
            this.customers.push(newCustomer);
            this.showAlert('Customer created successfully!', 'success');
        }
        
        this.closeModal();
        this.loadCustomersTable();
    }

    saveMaterial(formData, materialId) {
        const data = Object.fromEntries(formData);
        
        if (materialId) {
            const index = this.materials.findIndex(m => m.id === materialId);
            const oldQuantity = this.materials[index].quantity;
            this.materials[index] = { ...this.materials[index], ...data, quantity: parseInt(data.quantity), reorder_level: parseInt(data.reorder_level), cost_per_unit: parseFloat(data.cost_per_unit) };
            
            // Check if stock became low
            const newQuantity = parseInt(data.quantity);
            const reorderLevel = parseInt(data.reorder_level);
            if (newQuantity <= reorderLevel && oldQuantity > reorderLevel) {
                this.addNotification(`Low stock alert for ${data.name}`, 'warning');
            }
            
            this.showAlert('Material updated successfully!', 'success');
        } else {
            const newMaterial = {
                id: Math.max(...this.materials.map(m => m.id)) + 1,
                ...data,
                quantity: parseInt(data.quantity),
                reorder_level: parseInt(data.reorder_level),
                cost_per_unit: parseFloat(data.cost_per_unit)
            };
            this.materials.push(newMaterial);
            this.showAlert('Material created successfully!', 'success');
        }
        
        this.closeModal();
        this.loadMaterialsTable();
        this.loadDashboard();
    }

    saveWorker(formData, workerId) {
        const data = Object.fromEntries(formData);
        
        if (workerId) {
            const index = this.workers.findIndex(w => w.id === workerId);
            this.workers[index] = { ...this.workers[index], ...data };
            this.showAlert('Worker updated successfully!', 'success');
        } else {
            const newWorker = {
                id: Math.max(...this.workers.map(w => w.id)) + 1,
                ...data,
                hire_date: new Date()
            };
            this.workers.push(newWorker);
            this.showAlert('Worker created successfully!', 'success');
        }
        
        this.closeModal();
        this.loadWorkersTable();
        this.loadDashboard();
    }

    saveProduction(formData, productionId) {
        const data = Object.fromEntries(formData);
        
        if (productionId) {
            const index = this.production.findIndex(p => p.id === productionId);
            this.production[index] = { 
                ...this.production[index], 
                ...data, 
                order_id: parseInt(data.order_id), 
                quantity: parseInt(data.quantity), 
                assigned_worker_id: parseInt(data.assigned_worker_id),
                start_date: data.start_date ? new Date(data.start_date) : null
            };
            this.addNotification(`Production #${productionId} updated`, 'info');
            this.showAlert('Production updated successfully!', 'success');
        } else {
            const newProduction = {
                id: Math.max(...this.production.map(p => p.id)) + 1,
                ...data,
                order_id: parseInt(data.order_id),
                quantity: parseInt(data.quantity),
                assigned_worker_id: parseInt(data.assigned_worker_id),
                start_date: data.start_date ? new Date(data.start_date) : null,
                end_date: null
            };
            this.production.push(newProduction);
            this.addNotification(`New production #${newProduction.id} assigned`, 'info');
            this.showAlert('Production created successfully!', 'success');
        }
        
        this.closeModal();
        this.loadProductionTable();
        this.loadDashboard();
    }

    saveQC(formData, qcId) {
        const data = Object.fromEntries(formData);
        
        if (qcId) {
            const index = this.qualityControl.findIndex(q => q.id === qcId);
            this.qualityControl[index] = { 
                ...this.qualityControl[index], 
                ...data, 
                production_id: parseInt(data.production_id), 
                defect_count: parseInt(data.defect_count),
                checked_by: this.currentUser.id,
                check_date: new Date()
            };
            this.showAlert('QC record updated successfully!', 'success');
        } else {
            const newQC = {
                id: Math.max(...this.qualityControl.map(q => q.id)) + 1,
                ...data,
                production_id: parseInt(data.production_id),
                defect_count: parseInt(data.defect_count),
                checked_by: this.currentUser.id,
                check_date: new Date()
            };
            this.qualityControl.push(newQC);
            
            const status = data.qc_status === 'Pass' ? 'success' : 'warning';
            this.addNotification(`QC check ${data.qc_status.toLowerCase()} for production #${data.production_id}`, status);
            this.showAlert('QC record created successfully!', 'success');
        }
        
        this.closeModal();
        this.loadQualityTable();
        this.loadDashboard();
    }

    // Edit methods
    editOrder(id) { this.showOrderModal(id); }
    editCustomer(id) { this.showCustomerModal(id); }
    editMaterial(id) { this.showMaterialModal(id); }
    editWorker(id) { this.showWorkerModal(id); }
    editProduction(id) { this.showProductionModal(id); }
    editQC(id) { this.showQCModal(id); }

    // Delete methods
    deleteOrder(id) {
        if (confirm('Are you sure you want to delete this order?')) {
            this.orders = this.orders.filter(o => o.id !== id);
            this.showAlert('Order deleted successfully!', 'success');
            this.loadOrdersTable();
            this.loadDashboard();
        }
    }

    deleteCustomer(id) {
        if (confirm('Are you sure you want to delete this customer?')) {
            this.customers = this.customers.filter(c => c.id !== id);
            this.showAlert('Customer deleted successfully!', 'success');
            this.loadCustomersTable();
        }
    }

    deleteMaterial(id) {
        if (confirm('Are you sure you want to delete this material?')) {
            this.materials = this.materials.filter(m => m.id !== id);
            this.showAlert('Material deleted successfully!', 'success');
            this.loadMaterialsTable();
            this.loadDashboard();
        }
    }

    deleteWorker(id) {
        if (confirm('Are you sure you want to delete this worker?')) {
            this.workers = this.workers.filter(w => w.id !== id);
            this.showAlert('Worker deleted successfully!', 'success');
            this.loadWorkersTable();
            this.loadDashboard();
        }
    }

    deleteProduction(id) {
        if (confirm('Are you sure you want to delete this production?')) {
            this.production = this.production.filter(p => p.id !== id);
            this.showAlert('Production deleted successfully!', 'success');
            this.loadProductionTable();
            this.loadDashboard();
        }
    }

    deleteQC(id) {
        if (confirm('Are you sure you want to delete this QC record?')) {
            this.qualityControl = this.qualityControl.filter(q => q.id !== id);
            this.showAlert('QC record deleted successfully!', 'success');
            this.loadQualityTable();
            this.loadDashboard();
        }
    }

    // Utility methods
    openModal() {
        const modal = document.getElementById('modalContainer');
        if (modal) {
            modal.classList.remove('hidden');
        }
    }

    closeModal() {
        const modal = document.getElementById('modalContainer');
        if (modal) {
            modal.classList.add('hidden');
        }
    }

    showAlert(message, type) {
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert--${type}`;
        alertDiv.innerHTML = `
            <i class="fas fa-${this.getAlertIcon(type)}"></i>
            <span>${message}</span>
        `;
        
        const container = document.getElementById('alertContainer');
        if (container) {
            container.appendChild(alertDiv);
            
            setTimeout(() => alertDiv.classList.add('show'), 100);
            setTimeout(() => {
                alertDiv.classList.remove('show');
                setTimeout(() => alertDiv.remove(), 300);
            }, 3000);
        }
    }

    getAlertIcon(type) {
        const icons = {
            success: 'check-circle',
            error: 'exclamation-circle',
            warning: 'exclamation-triangle',
            info: 'info-circle'
        };
        return icons[type] || 'info-circle';
    }

    formatDate(date) {
        return new Date(date).toLocaleDateString();
    }

    formatDateInput(date) {
        return new Date(date).toISOString().split('T')[0];
    }

    getStatusClass(status) {
        const statusMap = {
            'Pending': 'pending',
            'In Production': 'in-progress',
            'Quality Check': 'in-progress',
            'Completed': 'completed',
            'Shipped': 'completed',
            'Delivered': 'completed',
            'Not Started': 'pending',
            'In Progress': 'in-progress',
            'On Hold': 'on-hold'
        };
        return statusMap[status] || 'pending';
    }

    getQCStatusClass(status) {
        const statusMap = {
            'Pass': 'pass',
            'Fail': 'fail',
            'Rework Needed': 'rework'
        };
        return statusMap[status] || 'pass';
    }

    calculateProgress(status) {
        const progressMap = {
            'Not Started': 0,
            'In Progress': 50,
            'Completed': 100,
            'On Hold': 25
        };
        return progressMap[status] || 0;
    }

    addNotification(message, type) {
        const newNotification = {
            id: Math.max(...this.notifications.map(n => n.id)) + 1,
            user_id: this.currentUser.id,
            message: message,
            type: type,
            is_read: false,
            created_at: new Date()
        };
        this.notifications.unshift(newNotification);
        this.updateNotificationCount();
    }

    markNotificationRead(id) {
        const notification = this.notifications.find(n => n.id === id);
        if (notification) {
            notification.is_read = true;
            this.updateNotificationCount();
            this.loadNotifications();
        }
    }

    markAllNotificationsRead() {
        this.notifications.forEach(n => {
            if (n.user_id === this.currentUser.id || this.currentUser.role === 'Admin') {
                n.is_read = true;
            }
        });
        this.updateNotificationCount();
        this.loadNotifications();
        this.showAlert('All notifications marked as read!', 'success');
    }

    updateNotificationCount() {
        if (!this.currentUser) return;
        
        const unreadCount = this.notifications.filter(n => 
            !n.is_read && (n.user_id === this.currentUser.id || this.currentUser.role === 'Admin')
        ).length;
        
        const badge = document.getElementById('notificationCount');
        if (badge) {
            if (unreadCount > 0) {
                badge.textContent = unreadCount;
                badge.classList.remove('hidden');
            } else {
                badge.classList.add('hidden');
            }
        }
    }

    getNotificationIcon(type) {
        const icons = {
            info: 'info-circle',
            success: 'check-circle',
            warning: 'exclamation-triangle',
            error: 'exclamation-circle'
        };
        return icons[type] || 'bell';
    }

    getNotificationTitle(type) {
        const titles = {
            info: 'Information',
            success: 'Success',
            warning: 'Warning',
            error: 'Error'
        };
        return titles[type] || 'Notification';
    }
}

// Initialize the application
let app;
document.addEventListener('DOMContentLoaded', () => {
    app = new GarmentProductionApp();
});