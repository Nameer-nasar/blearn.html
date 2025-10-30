def check_scope():
    def local():
        test = 'local test'
        print (test)

    def non_local():
        non_local test
        test = 'non local'

    def _global():
        test = 'global'

    test = "default"
    local()
    print('test value = '+test)

check_scope()